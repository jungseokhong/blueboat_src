#!/bin/bash  

roslaunch bluerov_bringup pipe_tracking.launch playback:=false &

python /usr/local/bin/mavproxy.py --master=udp:192.168.2.1:14550 --out=udp:192.168.2.1:14551 --out=udp:192.168.2.1:14552 --out=udp:192.168.2.1:14553 --speech

exec /home/TOsedach/Applications/QGroundControl.AppImage

