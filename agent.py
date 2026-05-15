import os
import glob
import PIL.Image
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# Initialize the client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def run_content_manager_agent():
    # 1. Gather all files from the ./data/ folder
    # This handles screenshots (.png, .jpg) and logs/data (.txt, .json, .csv)
    data_path = "./data/*"
    files_to_process = glob.glob(data_path)
    
    content_payload = [
        "You are a YouTube Content Manager. Analyze the provided screenshots and data files "
        "to give a technical breakdown of video performance, branding consistency, and "
        "strategic advice for the 'Hardware-to-Software' bridge project."
    ]

    # 2. Attach files to the prompt
    for file_path in files_to_process:
        ext = os.path.splitext(file_path)[1].lower()
        if ext in ['.png', '.jpg', '.jpeg']:
            img = PIL.Image.open(file_path)
            content_payload.append(img)
        else:
            with open(file_path, 'r') as f:
                content_payload.append(f"File Data ({os.path.basename(file_path)}): {f.read()}")

    # 3. Generate the analysis
    # Gemini 1.5 Flash is great for quick technical analysis of images
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=content_payload,
        config=types.GenerateContentConfig(
            system_instruction="Analyze YouTube creator data with technical precision and wit."
        )
    )

    print("-" * 30)
    print("ANALYSIS RESULTS:")
    print("-" * 30)
    print(response.text)

    return response.text

if __name__ == "__main__":
    answer = run_content_manager_agent()

    with open("output.txt", "w") as f:
        f.write(answer)

