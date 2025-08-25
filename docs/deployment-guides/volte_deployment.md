# VoLTE Deployment

Most of the following text is taken from [https://github.com/herlesupreeth/docker_open5gs/blob/master/README.md](https://github.com/herlesupreeth/docker_open5gs/blob/master/README.md). The deployment mentioned here will focus on using Kamailio for VoLTE & SMS services. We will not be trying the alternates provided in the herlesupreeth's repository.

## Pre-Deployment Checklist

The following steps must be completed before deploying the network.

- [ ] make sure that maximum resources can be dedicated to the deployment.

```bash
sudo ufw disable
sudo sysctl -w net.ipv4.ip_forward=1
sudo cpupower frequency-set -g performance
```

- [ ] Ensure all necessary hardware is connected and powered on.
- [ ] Verify that the Docker daemon is running.
- [ ] Check that the required Docker images are available locally.
- [ ] Confirm that the env file is correctly configured.

## Core Network Deployment (VoLTE Deployment)

### Starting Core Network Functions

First verify the configuration in `.env` file stored in `deployment/4g-volte-deploy/.env`.

To start the core network functions, run the following command:

```bash
# For 4G deployment only
docker compose -f deployment/volte/4g-volte-deploy.yaml up 
```
