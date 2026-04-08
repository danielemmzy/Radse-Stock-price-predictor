

from flask import Flask, render_template, request
import utils


app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict/', methods = ["GET", "POST"])
def predict():
    prediction = None
    
    if request.method == "POST":
        try:
            # Convert form data from string → float
            Open   = float(request.form.get("Open"))
            High   = float(request.form.get("High"))
            Low    = float(request.form.get("Low"))
            Volume = float(request.form.get("Volume"))

            # Now pass numbers to your preprocess function
            prediction = utils.preprocess(Open, High, Low, Volume)

        except ValueError:
            prediction = "Error: Please enter valid numbers only."
        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template('predict.html', prediction=prediction)



if __name__ == "__main__":
    app.run(debug=True)

