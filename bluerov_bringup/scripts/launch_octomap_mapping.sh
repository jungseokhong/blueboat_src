#!/bin/bash  

roslaunch bluerov_bringup octomap_mapping.launch playback:=false &

exec /home/TOsedach/Applications/QGroundControl.AppImage
