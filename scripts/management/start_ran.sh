#!/bin/bash
if [ -z "$1" ]; then
  echo "Error: Please provide the network type as a command-line argument (4G, 5G)."
  exit 1
fi

read -p "Is the GPSDO connected to GPS? (Y/N): "   confirm && [[ $confirm == [yY] || $confirm == [yY][eE][sS] ]] || exit 1
read -p "Is the GPSDO connected to USRP? (Y/N): "  confirm && [[ $confirm == [yY] || $confirm == [yY][eE][sS] ]] || exit 1
read -p "Is the USRP connected to power? (Y/N): "  confirm && [[ $confirm == [yY] || $confirm == [yY][eE][sS] ]] || exit 1
read -p "Is the USRP connected to USB3.0? (Y/N): " confirm && [[ $confirm == [yY] || $confirm == [yY][eE][sS] ]] || exit 1

# network_type="$1"

# if [ "$network_type" = "4G" ]; then
#   echo "Using 4G network settings."
#   # Add 4G-specific commands here
# elif [ "$network_type" = "5G" ]; then
#   echo "Using 5G network settings."
#   # Add 5G-specific commands here
# else
#   echo "Invalid network type. Please enter 4G or 5G."
#   exit 1
# fi


# echo "Copying the environment file"
# mv ./20-RAN/herlesupreeth_docker_open5gs/.env ./20-RAN/herlesupreeth_docker_open5gs/.env.bkp
# cp env ./20-RAN/herlesupreeth_docker_open5gs/.env
# echo "starting docker containers"
# docker compose -f ./20-RAN/herlesupreeth_docker_open5gs/.yaml up -d 
# sudo gnb -c ./20-RAN/gnb_configs/gnb_200.yml

exit 0