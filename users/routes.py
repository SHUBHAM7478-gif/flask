from flask import Blueprint

users_bp = Blueprint(
    "users",
    __name__,
    url_prefix="/users"
)

@users_bp.route('/users')
def users():
    return "User Page"


@users_bp.route('/profile')
def profile():
    return "User's profile Page"