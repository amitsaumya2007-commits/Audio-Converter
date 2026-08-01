from deepgram import DeepgramClient
import json

API_KEY= "YOUR_DEEPGRAM_API_KEY_HERE"  # Replace with your actual Deepgram API key

client = DeepgramClient(api_key=API_KEY)

# Read the local audio file as bytes
while True:
    try:
        file_path = input("Please enter the file path (with extension): ")
        with open(file_path, "rb") as file:
            audio_bytes = file.read()
            break
    except IOError:
        print("File not found. Please check the path and try again or Ctrl+C to exit.")
        continue


# Call Deepgram API
response = client.listen.v1.media.transcribe_file(
    request=audio_bytes,
    model="nova-3",   
    smart_format=True,
)

json_formatted_response = response.model_dump_json(indent=4)


with open("transcript.json","w+") as file:
    file.write(json_formatted_response)

with open("transcript.json","r") as file:
    json_content = json.load(file)


print(json_content["results"]["channels"][0]["alternatives"][0]["transcript"])