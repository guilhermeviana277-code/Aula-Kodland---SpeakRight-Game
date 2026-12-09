import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 10
sample_rate = 44100
translator = Translator()

print("Diga algo...")
recording = sd.rec(
    int(duration * sample_rate), 
    samplerate=sample_rate, 
    channels=1, 
    dtype=np.int16
)
sd.wait()

wav.write("output.wav", sample_rate, recording)
print("Gravação concluída, reconhecendo áudio...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="pt-BR")
    print("Você disse em português:", text)

    lang = input("Qual idioma deseja traduzir? Exemplo ('en' - Inglês): ")
    match lang:
        case 'en':
            text_en = translator.translate(text, src='pt', dest='en')
            print("Tradução para o inglês:", text_en.text)
        case 'es':
            text_es = translator.translate(text, src='pt', dest='es')
            print("Tradução para o espanhol:", text_es.text)

except sr.UnknownValueError:
    print("Fala não reconhecida.")
except sr.RequestError as e:
    print(f"Erro no serviço de reconhecimento: {e}")
except Exception as e:
    print(f"Erro na tradução: {e}")
