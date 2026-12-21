import pyttsx3
import speech_recognition as sr


engine=pyttsx3.init()


def speak(text):


    engine.say(text)
    engine.runAndWait()


def listen():

    recognizer=sr.Recognizer()

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            print("Speak now...")

            audio=recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=15
            )

        text=recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        print("You:",text)

        return text.lower()

    except sr.WaitTimeoutError:

        print("You did not speak in time.")

        return ""

    except sr.UnknownValueError:

        print("Sorry, I could not understand.")

        return ""

    except sr.RequestError:

        print("Speech recognition service is not available.")

        return ""