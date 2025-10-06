# Introduction
This package is intended to serve as common launch-point for all high-level BlueROV operations.  

# TODO
- Adapt high level launch files to work with se_sam
- Integrate into topside_ros_ws, if it makes sense to do so.

# Getting Started
The `launch` directory of this package contains several high-level launch files for different BlueROV mission profiles.  These include:

- `remote_operation.launch`
- `octomap_mapping.launch`
- `slam_mapping.launch`
- etc.

These files may accept a `playback` parameter (default=true), which will forego initializing any hardware and will instead only bring up what is necessary to review a bag file.

An `rviz` folder is also included, which contains visualization configurations corresponding to the various launch files.

# Launch File Format
In general, launch files may follow the following sequence:
1. Load robot description, referring to the `bluerov_description` package.
2. Launch hardware drivers (e.g. `sonar_oculus`, `dvl_pathfinder`, etc.)
3. Launch all vehicle subsystems (e.g. `se_sam`, etc.)
4. Launch high-level package correponding to the desired mission profile (e.g. `bluerov_control`, `octomap_server`, `bluerov_pipe_tracking`, etc.)
5. Any ROS utilities that are desired or required (e.g. static transforms, rosbag parameters, `rqt_graph`, etc.)


To run apriltag demo (with bag file):
```
roscore
rosparam set use_sim_time true
python camcal_sync_and_publish.py
ROS_NAMESPACE=usb_cam rosrun image_proc image_proc
roslaunch apriltag_ros continuous_detection.launch
rosbag play first_run_no_clock.bag --clock
roslaunch bluerov_bringup apriltag_slam_mapping.launch playback:=true
```