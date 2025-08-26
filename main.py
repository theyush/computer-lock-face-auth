import cv2
import speech_recognition as sr

def detect_face():
    cap = cv2.VideoCapture(0)
    detected = False
    print("Please position your face in front of the camera.")
    while True:
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        if len(faces) > 0:
            print("Face detected.")
            detected = True
            break
        cv2.imshow('Face Detection', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
    return detected

def authenticate_voice(secret_phrase="open sesame"):
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    print(f"Please say the secret phrase: '{secret_phrase}'")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        transcript = recognizer.recognize_google(audio)
        print("You said:", transcript)
        if transcript.lower() == secret_phrase.lower():
            print("Voice authentication successful.")
            return True
        else:
            print("Incorrect secret phrase.")
            return False
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return False
    except sr.RequestError as e:
        print("Error with the speech recognition service:", e)
        return False

def main():
    if detect_face():
        if authenticate_voice():
            print("Access granted!")
        else:
            print("Access denied due to voice authentication failure.")
    else:
        print("Access denied due to face detection failure.")

if __name__ == "__main__":
    main()