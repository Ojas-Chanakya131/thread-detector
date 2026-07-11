# Thread Detector

Detects whether a thread is present by finding the shadow line it casts
under diffused light, using OpenCV (adaptive threshold + morphology +
probabilistic Hough transform). Runs on a Raspberry Pi 3B+ with the Pi camera.

## Setup

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

On the Raspberry Pi, also install picamera2 via apt (see below).

## Usage

Test on saved images (any machine):

    python -m thread_detector.test_saved test_images/your_image.jpg

Live capture + check (Raspberry Pi only):

    python -m thread_detector.capture_and_check