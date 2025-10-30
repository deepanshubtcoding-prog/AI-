from flask import Flask, render_template, request
from get_vector import extractJson
import json

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get raw string input
        physics_raw = request.form.get('physics')
        chemistry_raw = request.form.get('chemistry')
        maths_raw = request.form.get('maths')

        try:
            print("physics raw:", physics_raw)
            print("type of physics raw:", type(physics_raw))
            physics = json.loads(physics_raw)
        except json.JSONDecodeError:
            physics = []
            print("⚠️ Physics input is not valid JSON")

        try:
            print("chemistry raw:", chemistry_raw)
            chemistry = json.loads(chemistry_raw)
        except json.JSONDecodeError:
            chemistry = []
            print("⚠️ Chemistry input is not valid JSON")

        try:
            print("maths raw:", maths_raw)
            maths = json.loads(maths_raw)
        except json.JSONDecodeError:
            maths = []
            print("⚠️ Maths input is not valid JSON")

        # # ✅ Now these are actual Python lists!
        # print("\n--- Parsed Inputs ---")
        # print("Physics Questions:", physics)
        # print("Chemistry Questions:", chemistry)
        # print("Maths Questions:", maths)
        # print("Physics Count:", len(physics))
        # print("Chemistry Count:", len(chemistry))
        # print("Maths Count:", len(maths))
        # print("---------------------\n")

        
        data = extractJson(physics, chemistry, maths)

        # Render back to page
        return render_template(
            'index.html',
            data=data,
            physics_input=physics_raw,
            chemistry_input=chemistry_raw,
            maths_input=maths_raw
        )

    return render_template('index.html')
if __name__ == '__main__':
    app.run(debug=True)


