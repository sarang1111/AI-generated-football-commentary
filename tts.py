from TTS.api import TTS
import torch

# load once (global)
tts = TTS(model_name="tts_models/en/vctk/vits", progress_bar=False, gpu=False)

def speak(text, speaker="p226"):
    """
    speaker options (examples):
    p226 = deep commentator-like
    p227 = energetic
    p228 = calm analyst
    """
    output_file = "output.wav"
    tts.tts_to_file(text=text, speaker=speaker, file_path=output_file)

    # play audio
    import os
    os.system(f'start {output_file}')
