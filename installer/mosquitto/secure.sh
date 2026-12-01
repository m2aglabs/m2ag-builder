#!/usr/bin/env bash
cp "$HOME"/m2ag-labs/installer/mosquitto/users "$HOME/m2ag-labs/config"
sudo cp "$HOME"/m2ag-labs/installer/mosquitto/defaults.conf /etc/mosquitto/conf.d
sudo sed -i 's*--HOME--*'"$HOME"'*g' /etc/mosquitto/conf.d/defaults.conf
sudo systemctl restart mosquitto
