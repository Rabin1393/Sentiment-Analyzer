from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def sentiment():
    result = ""
    text = ""

    if request.method == "POST":
        text = request.form["opinion"].lower()

        positive_words = ["good", "great", "excellent", "happy", "love", "awesome"]
        negative_words = ["bad", "worst", "sad", "hate", "poor", "terrible"]

        pos = sum(word in text for word in positive_words)
        neg = sum(word in text for word in negative_words)

        if pos > neg:
            result = "Positive"
        elif neg > pos:
            result = "Negative"
        else:
            result = "Neutral"

    return render_template("index.html", result=result, text=text)

if __name__ == "__main__":
    app.run(debug=True)
