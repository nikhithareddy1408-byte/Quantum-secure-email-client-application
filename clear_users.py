from app import app, db, User

with app.app_context():
    deleted = User.query.delete()
    db.session.commit()
    print(f"All old users cleared! Total deleted: {deleted}")
