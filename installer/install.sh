#!/usr/bin/env bash
#TODO: add prompt if no certs -- continue as non-ssl
#TODO: check for .m2ag-labs/secrets
echo "m2ag.labs thing installer 0.2.0"
echo "copyright 2021 https://m2aglabs.com"

if [ ! -f "$HOME/server.crt" ] || [ ! -f "$HOME/server.key" ];
then
    echo "No ssl certs found"
    echo "ssl certs should be generated and placed in $HOME/m2ag-labs/config/ssl"
    echo "installing for http"
fi


echo 'install services'
git clone https://github.com/m2ag-labs/m2ag-thing-builder.git "$HOME/m2ag-labs"
git clone https://github.com/m2ag-labs/m2ag-thing-client.git "$HOME/m2ag-labs/client"


mkdir config
mkdir config/available
mkdir config/ssl
mkdir device
mkdir device/helpers
if [ -f "$HOME/server.crt" ] && [ -f "$HOME/server.key" ] && [ -f "$HOME/rootca.crt" ];
then 
    mv server.crt config/ssl
    mv server.key config/ssl
    mv rootca.crt config/ssl
fi


echo 'create virtual environment'
cd m2ag-labs
python3 -m venv venv
source venv/bin/activate
python3 -m pip install wheel
pip3 install --upgrade setuptools
echo 'adafruit stuff'
pip3 install  adafruit-blinka 
echo 'flask'
pip3 install flask flask-cors flask-htpasswd htpasswd
echo 'install other stuff'
pip3 install paho-mqtt pyjwt

# default user -- pi / raspberry
cp "$HOME/m2ag-labs/installer/template/.htpasswd" "$HOME/m2ag-labs/config"
#copy default config:
cp "$HOME"/m2ag-labs/installer/template/server.json "$HOME"/m2ag-labs/config/server.json
cp "$HOME"/m2ag-labs/installer/template/enabled.json "$HOME"/m2ag-labs/config/enabled.json
cp "$HOME"/m2ag-labs/installer/template/secrets.py "$HOME"/m2ag-labs/config/secrets.py
sed -i 's*--HOSTNAME--*'"$HOSTNAME"'*g' "$HOME"/m2ag-labs/config/server.json


















