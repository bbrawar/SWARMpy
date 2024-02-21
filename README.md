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


**For Other info**
[https://vires.services/#Data](https://vires.services/#Data)
