#!/bin/bash
if [ -z "$1" ]; then
  echo "Error: Please provide the network type as a command-line argument (4G, 4G-VOLTE, 5G-SA, 5G-VONR)."
  exit 1
fi

network_type="$1"

echo "Copying the environment file"
if [ -f "./10-CORE/herlesupreeth_docker_open5gs/.env" ]; then
  echo ".env exists, replacing .env"
  cp env ./10-CORE/herlesupreeth_docker_open5gs/.env
else
  echo ".env does not exist"
  cp env ./10-CORE/herlesupreeth_docker_open5gs/.env
fi

if [ "$network_type" = "4G" ]; then
  echo "Using 4G network settings."
  cp ./10-CORE/docker_config/4g-volte-deploy.yaml ./10-CORE/herlesupreeth_docker_open5gs/4g-volte-deploy.yaml
  docker compose -f ./10-CORE/herlesupreeth_docker_open5gs/4g-volte-deploy.yaml up -d 
  sleep 2

elif [ "$network_type" = "4G-VOLTE" ]; then
  echo "Using 4G-VOLTE network settings."
  cp ./10-CORE/docker_config/4g-volte-deploy.yaml ./10-CORE/herlesupreeth_docker_open5gs/4g-volte-deploy.yaml
  docker compose -f ./10-CORE/herlesupreeth_docker_open5gs/4g-volte-deploy.yaml up -d 
  sleep 2

# Add 5G-specific commands here
elif [ "$network_type" = "5G" ]; then
  echo "Using 5G network settings."
  cp ./10-CORE/docker_config/sa-deploy.yaml ./10-CORE/herlesupreeth_docker_open5gs/sa-deploy.yaml
  docker compose -f ./10-CORE/herlesupreeth_docker_open5gs/sa-deploy.yaml up -d 
  sleep 2

# Add 5G-specific commands here
elif [ "$network_type" = "5G-VONR" ]; then
  echo "Using 5G-VONR network settings."
  cp ./10-CORE/docker_config/sa-vonr-deploy.yaml ./10-CORE/herlesupreeth_docker_open5gs/sa-vonr-deploy.yaml
  docker compose -f ./10-CORE/herlesupreeth_docker_open5gs/sa-vonr-deploy.yaml up -d 
  sleep 2
  
else
  echo "Invalid network type. Please enter 4G or 5G."
  exit 1
fi

exit 0