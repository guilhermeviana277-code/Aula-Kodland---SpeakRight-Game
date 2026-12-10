import random
import time as tm
import numpy as np
import scipy.io.wavfile as wav
import sounddevice as sd
import speech_recognition as sr

sample_rate = 44100
point = 0
heart = 3

print(" === Bem-Vindo ao SpeakRight === ")
tm.sleep(1)
print(
    "O seu objetivo no game é traduzir palavras em português para inglês"
    " usando sua voz!"
)
tm.sleep(1)

BANCO_PALAVRAS = {
    "facil": [
        ("casa", "house"),
        ("cachorro", "dog"),
        ("gato", "cat"),
        ("livro", "book"),
        ("água", "water"),
    ],
    "normal": [
        ("janela", "window"),
        ("cozinha", "kitchen"),
        ("espelho", "mirror"),
        ("viagem", "travel"),
        ("trabalho", "work"),
    ],
    "dificil": [
        ("conhecimento", "knowledge"),
        ("desenvolvimento", "development"),
        ("biblioteca", "library"),
        ("borboleta", "butterfly"),
        ("ambiente", "environment"),
    ],
}


def dificuldade(nivel):
    match nivel:
        case 1:
            return "facil", 10
        case 2:
            return "normal", 5
        case 3:
            return "dificil", 3
        case _:
            return None, None


def ouvirTraduzir_palavra(duration, resposta_correta):
    global point, heart  

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype=np.int16,
    )
    sd.wait()

    wav.write("output.wav", sample_rate, recording)
    print("Gravação concluída, reconhecendo áudio...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        fala_en = recognizer.recognize_google(audio, language="en-US")
        fala_limpa = fala_en.strip().lower()
        print(f"Você disse: '{fala_limpa}'")

        if fala_limpa == resposta_correta:
            print("Parabéns! Você acertou!")
            point += 1
            print(f"Pontos: {point}")
            tm.sleep(2)
        else:
            print(f"Você errou! A tradução correta era: '{resposta_correta}'")
            heart -= 1  
            print(f"Vidas restantes: {heart}")
            tm.sleep(2)

    except sr.UnknownValueError:
        print("Não entendi o que você falou. Tente pronunciar mais claro.")
    except sr.RequestError as e:
        print(f"Erro no serviço de reconhecimento: {e}")


while True:
    if heart <= 0:
        print(f"\nFim de jogo! Você perdeu! Pontuação final: {point}")
        break

    print("\nEscolha seu nível de dificuldade: ")
    try:
        op = int(input("Fácil - 1\nNormal - 2\nDifícil - 3\nSair - 4\n"))
    except ValueError:
        print("Digite apenas números de 1 a 4!")
        continue

    match op:
        case 1 | 2 | 3:
            nivel, duracao = dificuldade(op)
            pt, en = random.choice(BANCO_PALAVRAS[nivel])
            print(
                f"Sua palavra é: {pt.upper()}. Você terá {duracao} segundos para"
                " falar a resposta!"
            )
            tm.sleep(2)
            print("Diga a palavra...")
            ouvirTraduzir_palavra(duracao, en)

        case 4:
            print(f"Saindo do jogo... Pontuação final: {point}")
            break
        case _:
            print("Opção inválida!")
