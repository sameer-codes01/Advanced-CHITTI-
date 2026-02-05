import os
import sys
import getpass
from colorama import init, Fore, Style
from robot_core import RobotBrain
import file_ops

init(autoreset=True)

def main():
    print(Fore.CYAN + "[ROBOT] Gemini File System Robot Initializing...")
    
    # API Key check
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print(Fore.YELLOW + "GOOGLE_API_KEY environment variable not found.")
        api_key = getpass.getpass("Please enter your Google Gemini API Key: ")
    
    if api_key:
        api_key = api_key.strip() # Remove accidental whitespace
        os.environ["GOOGLE_API_KEY"] = api_key

    try:
        brain = RobotBrain(api_key)
    except Exception as e:
        print(Fore.RED + f"Failed to initialize Robot Brain: {e}")
        return

    print(Fore.GREEN + "Ready! Ask me to find or organize files.")
    print(Fore.CYAN + "Type 'exit' or 'quit' to stop.")

    while True:
        try:
            user_input = input(Fore.BLUE + "\nYou: " + Style.RESET_ALL)
            if user_input.lower() in ['exit', 'quit']:
                break
            
            if not user_input.strip():
                continue

            print(Fore.MAGENTA + "Thinking...", end='\r')
            
            intent = brain.process_command(user_input)
            
            # Clear "Thinking..." line
            print(" " * 20, end='\r')

            action = intent.get("action")
            params = intent.get("parameters", {})
            response_text = intent.get("response_text", "Done.")
            
            print(Fore.CYAN + f"[ROBOT]: {response_text}")
            
            if action == 'SEARCH':
                directory = params.get('directory', '.')
                extension = params.get('extension')
                recursive = params.get('recursive', True)
                
                print(Fore.YELLOW + f"[Searching for '{extension}' in '{directory}'...]")
                results = file_ops.list_files(directory, extension, recursive)
                
                if isinstance(results, list):
                    if not results:
                        print("No files found.")
                    else:
                        print(f"Found {len(results)} files:")
                        for f in results[:10]: # Limit output
                            print(f"- {f}")
                        if len(results) > 10:
                            print(f"...and {len(results)-10} more.")
                else:
                    print(Fore.RED + results)

            elif action == 'MOVE':
                directory = params.get('directory', '.')
                extension = params.get('extension')
                dest_folder = params.get('destination_folder')
                recursive = params.get('recursive', True)
                
                if not dest_folder:
                     print(Fore.RED + "Error: No destination folder specified.")
                     continue

                print(Fore.YELLOW + f"[Moving '{extension}' files from '{directory}' to '{dest_folder}'...]")
                
                # First find them
                files_to_move = file_ops.list_files(directory, extension, recursive)
                
                if isinstance(files_to_move, list) and files_to_move:
                     results = file_ops.move_files(files_to_move, dest_folder)
                     print(f"Moved {len(results)} files.")
                else:
                    print("No files found to move.")

            elif action == 'COUNT':
                 directory = params.get('directory', '.')
                 extension = params.get('extension')
                 count = file_ops.count_files(directory, extension)
                 print(f"Count: {count}")

            elif action == 'ERROR':
                print(Fore.RED + f"Error processing command.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(Fore.RED + f"An error occurred: {e}")

if __name__ == "__main__":
    main()
