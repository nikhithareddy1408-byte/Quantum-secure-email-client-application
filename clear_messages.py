from app import app, db, Message  # Import your main Flask app

with app.app_context():  # Use your Flask app context
    deleted = Message.query.delete()
    db.session.commit()
    print(f"All old messages cleared! Total deleted: {deleted}")
