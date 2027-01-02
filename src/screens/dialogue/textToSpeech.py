import numpy as np
import pygame
import random
from src.main.constants import *

SAMPLE_RATE = 22050

def generate_blip(frequency=400, duration=0.045):
    samples = int(SAMPLE_RATE * duration)

    # Generate a square wave
    t = np.arange(samples) / SAMPLE_RATE
    wave = np.sign(np.sin(2 * np.pi * frequency * t))

    # Apply a quick fade-out to prevent clicking
    envelope = np.linspace(1.0, 0.0, samples)

    # Convert to 16-bit audio
    volume = VOICE_VOLUME * MASTER_VOLUME
    audio = (wave * envelope * volume * 32767).astype(np.int16)

    return pygame.mixer.Sound(buffer=audio)
