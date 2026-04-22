def register_errors(app):
    @app.errorhandler(404)
    def not_found(e):
        return "404 - Page Not Found", 404