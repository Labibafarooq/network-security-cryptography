# Exercise 3

## Start the lab

Start the lab `docker-compose up --build -d`


## Stop the lab

Stop the lab: `docker-compose down`

## Useful commands

- Get a shell inside a container `docker-compose exec -it <service_name> bash` or `docker exec -it <container_name> bash`
- List running containers `docker-compose ps`


## Instructions

You will implement an OpenVPN server in the `gwcloudA` container. Then, you will add developerA and developerB to the vpn. 
For this exercise, you should first add firewall rules to remove all connections from outside the VPN and then add the required rules.

> Note: Developers of Site A should be granted access to both Production and Development server,while developers on Site B should only access the Development server.