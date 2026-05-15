## Install

1. python3.12 -m venv venv
2. pip install -r requirments.txt
3. Make the .env file:
    GEMINI_API_KEY=Your key here
4. Enter the Virtual Env:
    Linux:
        source ./venv/bin/activate
    Windows:
        ./venv/Scripts/Activate.ps1

5. put some data about your youtube channel inside of ./data/ folder
6. python agent.py
7. Output is both on console out and at ./output.txt (notice: it will overwrite this file each time it runs)