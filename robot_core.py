import warnings
warnings.filterwarnings("ignore")

import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

import time

class RobotBrain:
    def __init__(self, api_key=None):
        if not api_key:
            api_key = os.getenv("GOOGLE_API_KEY")
        
        if not api_key:
            raise ValueError("API Key is missing. Please set GOOGLE_API_KEY.")
            
        genai.configure(api_key=api_key)
        
        # Define the schema for structured output
        
        self.system_prompt = """
        You are a file system robot. You help users manage their files.
        You can perform the following actions:
        1. SEARCH: Find files based on extension or name.
        2. MOVE: Move files from one place to another.
        3. COUNT: Count files.
        
        Given a user command, you must output a JSON object with the following structure:
        {
            "action": "SEARCH" | "MOVE" | "COUNT" | "UNKNOWN",
            "parameters": {
                "directory": "directory to search in (default to current directory if not specified)",
                "extension": ".pdf" | ".txt" | null (file extension to look for, include dot),
                "destination_folder": "target folder path for move operations",
                "recursive": true | false (whether to search recursively)
            },
            "response_text": "A short natural language confirmation of what you are about to do. If there is an error, say so."
        }
        
        If the user command is strictly conversational or unclear, set action to "UNKNOWN" and provide a helpful response_text.
        ALWAYS return valid JSON. Do not return markdown formatted code blocks, just the raw JSON string.
        """
        
        # Auto-detect available model
        model_name = "models/gemini-1.5-flash" # Default preference
        try:
            available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
            
            # Priority list
            priorities = ["models/gemini-1.5-flash", "models/gemini-1.5-pro", "models/gemini-pro"]
            
            selected_model = None
            for p in priorities:
                if p in available_models:
                    selected_model = p
                    break
            
            if not selected_model:
                # Fallback to first compatible model
                for m in available_models:
                    if "gemini" in m:
                        selected_model = m
                        break
            
            if selected_model:
                model_name = selected_model
                print(f"Using model: {model_name}")
            else:
                 print(f"Warning: Could not auto-detect a specific Gemini model. Defaulting to {model_name}")

        except Exception as e:
            print(f"Warning: Model list failed ({e}). Defaulting to {model_name}")

        self.model = genai.GenerativeModel(
            model_name=model_name,
            system_instruction=self.system_prompt,
            generation_config={"response_mime_type": "application/json"}
        )

    def process_command(self, user_text):
        retries = 3
        delay = 2
        
        for attempt in range(retries):
            try:
                response = self.model.generate_content(user_text)
                return json.loads(response.text)
            except Exception as e:
                error_str = str(e)
                if "429" in error_str:
                    if attempt < retries - 1:
                        time.sleep(delay)
                        delay *= 2  # Exponential backoff
                        continue
                    else:
                        return {
                            "action": "ERROR",
                            "response_text": "Rate limit exceeded. Please wait a minute and try again.",
                            "parameters": {}
                        }
                
                return {
                    "action": "ERROR",
                    "response_text": f"Error interacting with Gemini: {e}",
                    "parameters": {}
                }
