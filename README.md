# SWARM
## To read and process SWARM data 

This repository currently provides data on electron density measurements obtained from the SWARM mission in `pandas` dataframe.

### Data Links:
1. Satellite A: https://swarm-diss.eo.esa.int/#swarm%2FLevel1b%2FEntire_mission_data%2FEFIx_LP%2FSat_A
2. Satellite B: https://swarm-diss.eo.esa.int/#swarm%2FLevel1b%2FEntire_mission_data%2FEFIx_LP%2FSat_B
3. Satellite C: https://swarm-diss.eo.esa.int/#swarm%2FLevel1b%2FEntire_mission_data%2FEFIx_LP%2FSat_C


### Requirements
1. Install required python packages ([info](https://spacepy.github.io/))
   ```
    pip3 install spacepy  
    pip3 install sphinx numpydoc
    ```
2. To read `.cdf` (https://spacepy.github.io/install_linux.html#id3) files first need to insall CDF library.

#### Steps to install CDF library
1. It is recommended to install the ncurses library; on Ubuntu and Debian:
   ```
   sudo apt-get install ncurses-dev
   ```

3. Download the latest [CDF library](http://cdf.gsfc.nasa.gov/). Choose the file ending in `-dist-all.tar.gz` from the `linux` directory. Untar and `cd` into the resulting directory. Then build:
   ```
   make OS=linux ENV=gnu CURSES=yes FORTRAN=no UCOPTIONS=-O2 SHARED=yes all
   ```
   Use `CURSES=no` if the curses library is not installed. (The distribution-specific directions above will install curses.)

5. Install:
   ```
   sudo make install
   ```

7. This usually installs the library into the default location `/usr/local/cdf`, where SpacePy can find it. If you choose to install elsewhere, see the CDF documentation, particularly the notes on the `CDF_BASE` and `CDF_LIB` environment variables. SpacePy uses these variables to find the library. If library is not found at `/usr/local/cdf` then can access the library from the resulting directory mentioned in the previous step.
8. This library can be accessed in `python` as following:
   ```
   import os
   os.environ["CDF_LIB"] = "/path/cdf39_0-dist-all/cdf39_0-dist/lib/" # call this before spacepy package
   import spacepy.pycdf as cdf
   ```


**For Other info**</br>
[https://vires.services/#Data](https://vires.services/#Data) </br>
[https://vires.services/hapi/](https://vires.services/hapi/)

### Available Datasets
This section lists the names of available datasets. Go to the following link to learn more about the datasets type and their parameters : [https://vires.services/hapi/](https://vires.services/hapi/)


|               Dataset Name              |
|:---------------------------------------:|
|              SW_MODx_SC_1B              |
|              SW_MAGx_LR_1B              |
|              SW_MAGx_HR_1B              |
|                  CS_MAG                 |
|               GRACE_x_MAG               |
|               GFx_FGM_ACAL              |
|               GO_MAG_ACAL               |
|              GO_MAG_ACAL_ML             |
|              SW_EFIx_LP_1B              |
|              SW_EFIxIDM_2_              |
|              SW_EFIxTIE_2_              |
|              SW_EFIx_TCTyy              |
|              SW_EEFxTMS_2F              |
|              SW_IBIxTMS_2F              |
|              SW_FACxTMS_2F              |
|              SW_TECxTMS_2F              |
|              SW_IPDxIRR_2F              |
|              SW_AEJxLPL_2F              |
|          SW_AEJxLPL_2F:Quality          |
|              SW_AEJxPBL_2F              |
|              SW_AEJxLPS_2F              |
|          SW_AEJxLPS_2F:Quality          |
|              SW_AEJxPBS_2F              |
| SW_AEJxPBS_2F:GroundMagneticDisturbance |
|              SW_AOBxFAC_2F              |
|              SW_MITx_LP_2F              |
|             SW_MITx_LP_2F:ID            |
|              SW_MITxTEC_2F              |
|             SW_MITxTEC_2F:ID            |
|              SW_PPIxFAC_2F              |
|             SW_PPIxFAC_2F:ID            |


# Other tool 
To download swarm EFI data between a time range.  https://github.com/bbrawar/SWARM/blob/main/swarm_data_downloader.py


This script is a tool to download SWARM data in bulk between a time range. 

(Note: This script, by far, can download the data if the data file is complete, i.e. between time 000000 and 235959. In other cases, download the file manually.)

