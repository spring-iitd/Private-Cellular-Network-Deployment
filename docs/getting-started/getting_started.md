# Getting Started

Before getting started fully with the project, you need to set up a Python virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## SIM Card Check

Connect a SIM card to your desktop and ensure it is recognized. You can do this by navigating to `./tools/pysim` and running the following command:

```bash
./tools/pysim/pySim-read.py -p0 >> ./shared/sample.txt
./tools/pysim/pySim-read.py --adm1 <adm1_value> --dump > ./shared/secret_sample.txt
```

This command will list all the available data on the SIM card connected to your system and save it in a [sample.txt](/shared/sample.txt) file and a [secret_sample.txt](/shared/secret_sample.txt) file. The second command extracts the secret data (Ki, OPC) from the SIM card.

## USRP Check

Ensure that the USRP device is connected and recognized by your system. If you have not installed the drives for USRP on your host machine, you can look at the [documentaion here.](https://files.ettus.com/manual/page_install.html) You can check this by running the following command:

```bash
uhd_find_devices
```

This command will list all the available USRP devices connected to your system. Make sure your USRP device is listed before proceeding.

---

Read the [SIM Card Configuration](./sim_configuration.md) documentation next.

## Building Docker Containers
