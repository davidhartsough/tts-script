import edge_tts

# get text from a txt file
filename_base: str = "example"
input_txt_filename: str = filename_base + ".txt"
with open(input_txt_filename, "r") as text_file:
    text_content: str = text_file.read()

voice_model: str = "en-US-AvaNeural"
output_mp3_filename: str = filename_base + ".mp3"

communicate = edge_tts.Communicate(text_content, voice_model)
communicate.save_sync(output_mp3_filename)
