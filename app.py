from flask import Flask, Response, request
from plivo import plivoxml

app = Flask(__name__)

BASE_URL = "https://unusual-moonscape-festive.ngrok-free.dev"
OTP = "1605"


def make_get_input(action, num_digits, speak_text):
    get_input = plivoxml.GetInputElement(
        action=action,
        method="POST",
        input_type="dtmf",       
        num_digits=num_digits,   
        finish_on_key="#",       
    )
    get_input.add(plivoxml.SpeakElement(speak_text))
    return get_input


@app.route("/answer", methods=["GET", "POST"])
def answer():
    response = plivoxml.ResponseElement()
    response.add(make_get_input(
        action=f"{BASE_URL}/otp-check",
        num_digits=4,
        speak_text="Enter your 4 digit OTP.",
    ))
    return Response(response.to_string(), mimetype="application/xml")


@app.route("/otp-check", methods=["POST"])
def otp_check():
    digits = request.form.get("Digits")
    print("Entered OTP:", repr(digits))

    response = plivoxml.ResponseElement()
        #checking OTP
    if digits == OTP:
        response.add(make_get_input(
            action=f"{BASE_URL}/language",
            num_digits=1,
            speak_text="OTP is correct. Press 1 for English. Press 2 for Spanish.",
            ))
        
    else:
        response.add(plivoxml.SpeakElement("Wrong OTP. Please try again."))
        response.add(plivoxml.RedirectElement(f"{BASE_URL}/answer", method="POST"))

    return Response(response.to_string(), mimetype="application/xml")


@app.route("/language", methods=["POST"])
def language():
    digit = request.form.get("Digits", "")
    print("Language Selected:", digit)

    response = plivoxml.ResponseElement()

    if digit == "1":
        response.add(make_get_input(
            action=f"{BASE_URL}/action/en",
            num_digits=1,
            speak_text="English selected. Press 1 to play audio. Press 2 to forward the call.",
        ))
    elif digit == "2":
        response.add(make_get_input(
            action=f"{BASE_URL}/action/es",
            num_digits=1,
            speak_text="Spanish selected. Press 1 to play audio. Press 2 to forward the call.",
        ))
    else:
        response.add(plivoxml.SpeakElement("Invalid input."))
        response.add(plivoxml.RedirectElement(f"{BASE_URL}/answer", method="POST"))

    return Response(response.to_string(), mimetype="application/xml")


@app.route("/action/<lang>", methods=["POST"])
def action(lang):
    digit = request.form.get("Digits", "")
    print("Action:", digit, "Language:", lang)

    response = plivoxml.ResponseElement()

    if digit == "1":
        response.add(plivoxml.PlayElement("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"))
    elif digit == "2":
        dial = plivoxml.DialElement()
        dial.add(plivoxml.NumberElement("+916398490773"))
        response.add(dial)
    else:
        response.add(plivoxml.SpeakElement("Invalid input."))
        response.add(plivoxml.RedirectElement(f"{BASE_URL}/answer", method="POST"))

    return Response(response.to_string(), mimetype="application/xml")


if __name__ == "__main__":
    app.run(port=5000, debug=True)