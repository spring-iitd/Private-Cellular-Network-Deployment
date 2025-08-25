# Basic Deployment 5G

Most of the following text is taken from [https://github.com/herlesupreeth/docker_open5gs/blob/master/README.md](https://github.com/herlesupreeth/docker_open5gs/blob/master/README.md). The basic deployment only focuses on getting internet setup for the devices and not any services like SMS or Voice calls.



Added a GPS Reference Clock to stabilise the USRP signal.​

Identified LTE and NR bands congruent with Antennas, UEs,
and USRPs.​

Selected frequencies:​

5G-NR: Band 3 at 1850 MHz​

LTE: Band 5 at 881.5 MHz​


## Pre-deployment Setup

The following steps must be completed before deploying the 4G or 5G network. This lets us make sure that maximum resources can be dedicated to the deployment.

```bash
sudo ufw disable
sudo sysctl -w net.ipv4.ip_forward=1
sudo cpupower frequency-set -g performance
```

### Pre-Flight Checklist

- [ ] Ensure all necessary hardware is connected and powered on.
- [ ] Verify that the Docker daemon is running.
- [ ] Check that the required Docker images are available locally.
- [ ] Confirm that the env file is correctly configured.

## Core Network Deployment (4G Deployment)

### Starting Core Network Functions

First verify the configuration in `env` file stored in `deployment/basic-4G/env`.

To start the core network functions, run the following command:

```bash
# For 4G deployment only
docker compose -f deployment/basic-4G/4g-internet-deploy.yaml up 
```

### Adding Subscribers to the Core Network Database

Within the `./scripts/setup/` directory, you can find a script to add subscribers to the core network database. Before running the script, you should modify `subscribers.csv` to add the necessary subscriber information. Run the following command to add users to your Open5GS database.

```bash
python ./scripts/setup/subscriber_add.py
```

## Radio Network Deployment (4G Deployment)

### Check Compatibility with desired UE

All User Equipment (UE) may not be compatible with all network configurations. First, match the UE supported bands with the correct radio antenna capabilities. For instance, through some experimentation we figured, Band 5 (881.5 MHz) works for Google Pixel 7a, and we can use VERT 900 antenna

Since, we want to use Band 5, we need to set the correct EARFCN values, these can be calculated using one of the online EARFCN calculators [^1].

Now make the changes to the `./deployment/basic-4G/srslte/rr_enb.conf` file to reflect the correct antenna configuration and change the value `dl_earfcn` to `2525`.

### Launching the Radio Network

Use the following command to start your radio network and connect it to the core network:

```bash
# For 4G deployment only
docker compose -f deployment/basic-4G/srsenb.yaml up
```

## Connecting Mobile Phone to Private Network

To connect your mobile phone to the private network, follow these steps:

1. **Enable Mobile Data and Roaming**: Make sure mobile data is enabled on your phone.
2. **Check the Access Point**: Check you have the default access point stored and it is configured correctly. Match the AP settings with that available in the WebUI.
3. **Flight Mode**: Toggle your phone in flight mode and back.
4. **Select Network**: Go to your phone's network settings and select the option to manually choose a network.
5. **Connect to the Network**: Look for the network name (SSID) corresponding to your private network and connect to it, it should be `99970` / `Open5GS` for the default values.
6. **Connect to Some Web Resource**: Check the speed of your connection by going to `fast.com` .

[^1]: <https://5g-tools.com/4g-lte-earfcn-calculator/>

5G NR ARFCN Calculator
Enter the Frequency, MHz* 1850
5G NR ARFCN result 370000