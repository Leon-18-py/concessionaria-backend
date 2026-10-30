from app.extensions import db


class BaseRepository:

    @staticmethod
    def commit():
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

    @staticmethod
    def rollback():
        db.session.rollback()
