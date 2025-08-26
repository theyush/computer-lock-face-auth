# Computer Lock Face Auth

## Overview
This project aims to enhance computer security by locking the computer after login and ensuring it can only be accessed after successful face detection and the spoken secret sentence. The idea is to use facial recognition technology combined with voice recognition to create a dual authentication system that provides a higher level of security compared to traditional password systems.

## Features
- **Face Detection:** Utilizes a camera to detect the user's face and verify identity.
- **Voice Authentication:** Requires the user to speak a secret sentence to unlock the computer.
- **Secure Locking Mechanism:** Automatically locks the computer after a set period of inactivity.

## Technologies Used
- Facial Recognition Libraries (e.g., OpenCV, dlib)
- Voice Recognition Libraries (e.g., Google Speech API)
- Python/C++ for implementation

## Installation
To install the required libraries, use:
```bash
pip install opencv-python dlib SpeechRecognition
```

## Usage
1. Run the application after logging into your computer.
2. The system will prompt for face detection.
3. Upon successful face detection, the system will ask for the spoken secret sentence.

## Future Work
- Improve face detection accuracy.
- Implement multi-user support.
- Add mobile notifications for unauthorized access attempts.

## License
This project is licensed under the MIT License.
