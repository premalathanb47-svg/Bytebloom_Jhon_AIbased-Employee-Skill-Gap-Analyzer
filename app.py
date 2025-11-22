from app import routes as _routes
if __name__ == "__main__":
    _routes.app.run(host="127.0.0.1", port=5000, debug=True)
