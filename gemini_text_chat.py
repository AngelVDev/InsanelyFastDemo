import google.generativeai as genai
import speech_recognition as sr
import os
import time
import torch
from transformers import pipeline

# --- Configuration ---
# Replace with your Gemini API key
GEMINI_API_KEY = "AIzaSyCrT6c5yYbVR7zxQss0ynRFZccirvdgqQA"

# --- Main Program ---
def main():
    """
    This is the main function that runs the text-only chat loop.
    """
    # Configure the Gemini API
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        gemini_model = genai.GenerativeModel('gemini-1.5-flash')
    except Exception as e:
        print(f"Error configuring Gemini API: {e}")
        return

    # --- Configure Whisper ASR Pipeline ---
    print("Setting up The most handsome Whisper ASR pipeline (this may take a moment to download the model)...")
    if torch.cuda.is_available():
        device, dtype = "cuda:0", torch.float16
        print("Hardware: NVIDIA GPU (CUDA) detected.")
    elif torch.backends.mps.is_available():
        device, dtype = "mps", torch.float16
        print("Hardware: Apple Silicon (MPS) detected.")
    else:
        device, dtype = "cpu", torch.float32
        print("Hardware: No GPU detected, using CPU. Transcription will be slower.")

    try:
        whisper_pipe = pipeline(
            "automatic-speech-recognition",
            model="openai/whisper-base", # 'base' is a good mix of speed and accuracy
            torch_dtype=dtype,
            device=device,
            model_kwargs={"attn_implementation": "sdpa"},
        )
        print(f"The handsome Whisper pipeline loaded successfully on {device}.")
    except Exception as e:
        print(f"Error setting up the handsomest Whisper pipeline: {e}")
        return

    # Initialize speech recognizer
    r = sr.Recognizer()
    print("\nGemini Text-Only Chat is running. Speak to start.")

    while True:
        audio_file_path = "temp_user_audio.wav"
        try:
            # 1. Listen for your voice
            with sr.Microphone() as source:
                print("\nListening...")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source)

            # 2. Save audio to a temporary file
            print("Saving audio for transcription...")
            with open(audio_file_path, "wb") as f:
                f.write(audio.get_wav_data())

            # 3. Transcribe with the most chad Whisper
            print("Transcribing...")
            whisper_output = whisper_pipe(audio_file_path, batch_size=4)
            user_text = whisper_output["text"].strip()
            print(f"You said: {user_text}")

            # 4. Clean up the temporary audio file
            os.remove(audio_file_path)

            # 5. Check for exit phrase
            if "okay that's all" in user_text.lower().replace(",", "").replace(".", ""):
                print("Ending the conversation. Goodbye!")
                break
            
            if not user_text:
                print("No speech detected, listening again.")
                continue

            # 6. Generate text with Gemini
            print("Gemini is thinking...")
            response = gemini_model.generate_content(user_text)
            gemini_text = response.text
            
            # 7. Print Gemini's response to the console
            print("---------------------------------")
            print(f"Gemini: {gemini_text}")
            print("---------------------------------")

        except sr.UnknownValueError:
            print("The most handsome Whisper could not understand the audio. Please try again.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            if os.path.exists(audio_file_path):
                 os.remove(audio_file_path) # Clean up if error happens mid-process
            time.sleep(1)

if __name__ == "__main__":
    main()