# Advanced-CHITTI- (Gemini File System Robot) 🤖

This Python program uses Google's Gemini AI to execute file system commands using natural language. You can ask it to find files, count them, or organize them into folders.

## Setup

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **API Key**:
    - You need a valid Google Gemini API Key.
    - The program will ask for it on first run, or you can set it as an environment variable: `$env:GOOGLE_API_KEY="your_key_here"`

## Usage

Run the robot:

```bash
python main.py
```

### Example Commands

- **Search**: "Find all PDF files in the current folder."
- **Count**: "How many text files are in D:\Data?"
- **Organize**: "Move all jpg images to a folder called Photos."

## Notes

- The robot uses `gemini-1.5-flash` for efficiency and free-tier compatibility.
- Files are moved, not copied, so be careful with "Move" commands!
