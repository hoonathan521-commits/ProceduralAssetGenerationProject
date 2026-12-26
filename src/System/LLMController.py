import os 
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
secondary_client = OpenAI(api_key=os.environ.get("NVIDIA_API_KEY"))

#Read files for NVIDIA 
def read_file(file_path): 
    with open(file_path, "r") as file: 
        return file.read()
def read_imported_files(imported_files): 
    return {file: read_file(file) for file in imported_files}

nvidia_headers = {
    "Authorization": f"Bearer {os.environ.get("NVIDIA_API_KEY")}", 
    "Content-Type": "application/json"
}
client_models = ["deepseek-v4-flash", "meta/llama3-70b-instruct"]

def generate(prompt, file_imports=None):
    print("In Progress...")