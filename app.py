from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def inicio():
        return (
            "<h1>Aplicación web en Python</h1>"
            "<p>Empaquetada con Docker y publicada en GHCR.</p>"
        )

    @app.route("/health")
    def health():
        return jsonify(status="ok")

    @app.route("/sumar/<int:a>/<int:b>")
    def sumar(a, b):
        return jsonify(resultado=a + b)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
