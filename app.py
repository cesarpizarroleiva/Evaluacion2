from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Aplicación de muestra corriendo en puerto 8888 (Evaluación Unidad 2)"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8888)
