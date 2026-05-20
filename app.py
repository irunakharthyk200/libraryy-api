from flask import Flask, jsonify, request

books = []

def create_app():
    app = Flask(__name__)

    @app.route("/api/books", methods=["POST"])
    def create_book():
        data = request.get_json()

        book = {
            "title": data["title"],
            "created_by": data["created_by"],
            "status": "available"
        }

        books.append(book)

        return jsonify(book), 201

    return app