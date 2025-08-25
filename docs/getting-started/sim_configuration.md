# SIM Configuration

Using the virtual environment already setup along with the ADM keys provided by the SIM card vendor, you can query the card for default values and change them when required. This can be done with the following commands.

```bash
# Common used commands for SIM programming: 
./tools/sysmo-usim-tool/sysmo-isim-tool.sja5.py -a <ADM-KEY> -d  # dump the SIM details
./tools/sysmo-usim-tool/sysmo-isim-tool.sja5.py -a <ADM-KEY> --set-imsi 001010000113700 # set IMSI
./tools/sysmo-usim-tool/sysmo-isim-tool.sja5.py -a <ADM-KEY> --key # show key
./tools/sysmo-usim-tool/sysmo-isim-tool.sja5.py -a <ADM-KEY> --opc # show opc
```

> [!IMPORTANT]  
> Depending on which device being used the SIMs may require you to enable SUCI. Further, IMS is generally required as well by UEs like iPhones. See this <https://github.com/herlesupreeth/docker_open5gs/discussions/248> on steps to enable this.
> ![](/docs/images/iPhones-1.png)
> ![](/docs/images/iPhones-2.png)
>
> The scripts that are provided in this repository by [herlesupreeth](https://github.com/herlesupreeth) in `./tools/herlesupreeth_docker_open5gs/sim` to configure the SIMs.They may require adjustments to work.
> <https://docs.srsran.com/projects/project/en/latest/tutorials/source/cotsUE/source/index.html#id4>

Once the SIM card is prepared, you need to manually add profiles for IMS and internet for your network on the device.
