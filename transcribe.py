import whisper

model=whisper.load_model("base")

result=model.transcribe("C:\\Workspace\\Projects\\FYP\\Transcription\\SPEAKER_00.wav")

print(result["text"])