from pathlib import Path
from passlib.apache import HtpasswdFile


HTPASSWD_PATH = Path(__file__).resolve().parent.parent / 'config' / '.htpasswd'


class Password:
    @staticmethod
    def change_password(data):
        userdb = HtpasswdFile(str(HTPASSWD_PATH), autosave=True)
        if userdb.get_hash(data['user']) is None:
            return False
        userdb.set_password(data['user'], data['password'])
        return Password.get_users()

    @staticmethod
    def add_user(data):
        userdb = HtpasswdFile(str(HTPASSWD_PATH), autosave=True)
        if userdb.get_hash(data['user']) is not None:
            return False
        userdb.set_password(data['user'], data['password'])
        return Password.get_users()

    @staticmethod
    def delete_user(data):
        userdb = HtpasswdFile(str(HTPASSWD_PATH), autosave=True)
        if not userdb.delete(data['user']):
            return False
        return Password.get_users()

    @staticmethod
    def get_users():
        return HtpasswdFile(str(HTPASSWD_PATH)).users()
