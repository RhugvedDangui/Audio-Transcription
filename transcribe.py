import whisper

model=whisper.load_model("base")

result=model.transcribe("C:\\Workspace\\Projects\\FYP\\Transcription\\SPEAKER_00.wav")

transcript_text = result["text"].strip()
output_path = "C:\\Workspace\\Projects\\FYP\\Transcription\\transcript.txt"

with open(output_path, "w", encoding="utf-8") as f:
	f.write(transcript_text)

print(transcript_text)
print(f"Transcript saved to: {output_path}")