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

echo 'update the system'
sudo apt update
sudo apt upgrade -y
echo 'install some tools'
sudo apt install mc git i2c-tools python3-pip python3-venv python3-pigpio mosquitto -y

echo 'install services'
git clone https://github.com/m2ag-labs/m2ag-thing-builder.git "$HOME/m2ag-labs"
git clone https://github.com/m2ag-labs/m2ag-thing-client.git "$HOME/m2ag-labs/client"

mkdir "$HOME"/m2ag-labs
mkdir "$HOME"/m2ag-labs/config
mkdir "$HOME"/m2ag-labs/config/available
mkdir "$HOME"/m2ag-labs/config/ssl
mkdir "$HOME"/m2ag-labs/device
mkdir "$HOME"/m2ag-labs/device/helpers
if [ -f "$HOME/server.crt" ] && [ -f "$HOME/server.key" ] && [ -f "$HOME/rootca.crt" ];
then 
    mv server.crt "$HOME/m2ag-labs/config/ssl"
    mv server.key "$HOME/m2ag-labs/config/ssl"
    mv rootca.crt "$HOME/m2ag-labs/config/ssl"
fi


echo 'create virtual environment'
cd m2ag-labs
python3 -m venv venv
source venv/bin/activate
python3 -m pip install wheel
pip3 install --upgrade setuptools
echo 'adafruit stuff'
pip3 install RPI.GPIO adafruit-blinka pigpio
echo 'flask'
pip3 install flask flask-cors flask-htpasswd htpasswd
echo 'install other stuff'
pip3 install psutil paho-mqtt pyjwt
echo 'setup systemd'
# set correct path in service files
sudo cp "$HOME/m2ag-labs/installer/systemd/m2ag-builder.service" /etc/systemd/system/m2ag-builder.service
sudo sed -i 's*--HOME--*'"$HOME"'*g' /etc/systemd/system/m2ag-builder.service
sudo sed -i 's*--USER--*'"$USER"'*g' /etc/systemd/system/m2ag-builder.service
sudo cp "$HOME/m2ag-labs/installer/systemd/m2ag-core.service" /etc/systemd/system/m2ag-core.service
sudo sed -i 's*--HOME--*'"$HOME"'*g' /etc/systemd/system/m2ag-core.service
sudo sed -i 's*--USER--*'"$USER"'*g' /etc/systemd/system/m2ag-core.service
# default user -- pi / raspberry
cp "$HOME/m2ag-labs/installer/template/.htpasswd" "$HOME/m2ag-labs/config"
#copy default config:
cp "$HOME"/m2ag-labs/installer/template/server.json "$HOME"/m2ag-labs/config/server.json
cp "$HOME"/m2ag-labs/installer/template/enabled.json "$HOME"/m2ag-labs/config/enabled.json
cp "$HOME"/m2ag-labs/installer/template/secrets.py "$HOME"/m2ag-labs/config/secrets.py
sed -i 's*--HOSTNAME--*'"$HOSTNAME"'*g' "$HOME"/m2ag-labs/config/server.json
# TODO: fix this
# KEY=$((</dev/urandom LC_ALL=C tr -dc '[:print:]' | head -c 64)2>&1)
# sed -i -e 's*--SECRETKEY--*"${KEY}"*g' "$HOME"/m2ag-labs/config/secrets.py
#create needed directories
sudo systemctl daemon-reload
sudo systemctl enable m2ag-builder
sudo systemctl enable mosquitto
# sudo systemctl enable m2ag-core
# Start api service last
sudo systemctl start m2ag-builder
sudo systemctl restart mosquitto
















