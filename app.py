from flask import Flask, request, render_template
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("trainees.csv")
df['national_id'] = df['national_id'].astype(str).str.strip()

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/verify")
def verify():
    nid = request.args.get("nid")
    user_data = df[df['national_id'] == nid]

    if user_data.empty:
        return f"❌ لم يتم العثور على بيانات للرقم القومي: {nid}"

    name = user_data['name'].values[0]
    trainings = user_data[['training_name', 'start_date', 'end_date']].to_dict(orient='records')

    return render_template("verify.html", name=name, nid=nid, trainings=trainings)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
