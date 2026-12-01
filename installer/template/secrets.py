# This file is where you keep secret settings, passwords, and tokens!
# If you put them in the code you risk committing that info or sharing it

secrets = {
    'mqtt_id' : '',
    'mqtt_password' : '',
    'mqtt_broker': "127.0.0.1",
    'mqtt_tls': False,
    'mqtt_ca' : '',
    'mqtt_insecure': False,
    'mqtt_port': 1883,
    'mqtt_ka' : 30
    }

jwt_secrets = {
        "secret_key": "--SECRETKEY--",
        'auth_ttl': 315360000, # 10 years
        "jwt_options": {
            "verify_signature": True,
            "verify_exp": False,
            "verify_nbf": False,
            "verify_iat": False,
            "verify_aud": False
        }
    }