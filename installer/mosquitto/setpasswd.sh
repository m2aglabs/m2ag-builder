#!/usr/bin/env bash
mosquitto_passwd -b "$HOME"/m2ag-labs/config/users $1 $2
sudo systemctl restart mosquitto
