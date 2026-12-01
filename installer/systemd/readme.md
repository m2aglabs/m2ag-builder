Systemd files to start the services:

Commands: 
sudo systemctl status <service name>
sudo systemctl start <service name>
sudo systemctl enable <serice name>
sudo systemctl daemon-reload

Place in /etc/systemd/system

Reference:

https://blog.miguelgrinberg.com/post/running-a-flask-application-as-a-service-with-systemd
