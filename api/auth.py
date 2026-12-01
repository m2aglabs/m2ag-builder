import datetime
import jwt

from config.secrets import jwt_secrets as secrets


class Auth:
    """
        Handle to auth method.
        This method aim to provide a new authorization token
        What should the payload be? Just a key for now.
    """
    @staticmethod
    def get_random():
        import random
        import string
        rando = string.ascii_lowercase + string.digits
        return {'random' : ''.join(random.choice(rando) for i in range(100))}

    @staticmethod
    def get_token():
        """
            Encode a new token with JSON Web Token (PyJWT)
        """
        # TODO: add params here
        encoded = jwt.encode({
            'context': 'reserved',
            'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=secrets['auth_ttl'])},
            secrets['secret_key'],
            algorithm='HS256'
        )
        # raspian desktop full -- this returns a buffer and needs to be decoded - currently pyjwt 1.7.0
        # raspian lite -- returns a string -- version pyjwt 2.0.0
        if isinstance(encoded, str):
            return {'token': encoded}
        else:
            return {'token': encoded.decode('ascii')}