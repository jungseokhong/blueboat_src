#!/bin/bash  

roslaunch bluerov_bringup remote_operation.launch playback:=false &

exec /home/TOsedach/Applications/QGroundControl.AppImage
