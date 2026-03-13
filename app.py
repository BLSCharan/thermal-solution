from flask import Flask, jsonify
from thermal_model import T_junction, R_hs

app = Flask(__name__)

@app.route("/thermal")

def thermal_result():

    return jsonify({
        "heat_sink_resistance": R_hs,
        "junction_temperature": T_junction
    })

if __name__ == "__main__":
    app.run(debug=True)