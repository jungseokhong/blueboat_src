#! /usr/bin/python3

import rospy
import yaml
from sensor_msgs.msg import CameraInfo
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError
import cv2
from visualization_msgs.msg import MarkerArray
import csv
from collections import deque





def yaml_to_CameraInfo(yaml_fname):
    """
    Parse a yaml file containing camera calibration data (as produced by
    rosrun camera_calibration cameracalibrator.py) into a
    sensor_msgs/CameraInfo msg.

    Parameters
    ----------
    yaml_fname : str
        Path to yaml file containing camera calibration data

    Returns
    -------
    camera_info_msg : sensor_msgs.msg.CameraInfo
        A sensor_msgs.msg.CameraInfo message containing the camera calibration
        data
    """
    # Load data from file
    with open(yaml_fname, "r") as file_handle:
        calib_data = yaml.load(file_handle)
    # Parse
    camera_info_msg = CameraInfo()
    camera_info_msg.width = calib_data["image_width"]
    camera_info_msg.height = calib_data["image_height"]
    camera_info_msg.K = calib_data["camera_matrix"]["data"]
    camera_info_msg.D = calib_data["distortion_coefficients"]["data"]
    camera_info_msg.R = calib_data["rectification_matrix"]["data"]
    camera_info_msg.P = calib_data["projection_matrix"]["data"]
    camera_info_msg.distortion_model = calib_data["distortion_model"]
    return camera_info_msg


def image_callback(msg):
    time = msg.header.stamp
    print("Received an image at time: " + str(time))
    filename = "bluerov_underwater_calibration_(1080p).yaml"
    #filename = "bluerov_underwater_calibration.yaml"


    # Parse yaml file
    camera_info_msg = yaml_to_CameraInfo(filename)

    # Initialize publisher node
    #rospy.init_node("camera_info_publisher", anonymous=True)
    publisher = rospy.Publisher("/usb_cam/camera_info", CameraInfo, queue_size=10)
    camera_info_msg.header.stamp = time
    publisher.publish(camera_info_msg)

    # Spin until ctrl + c
    #rospy.spin()
    #csvfile.close()

if __name__ == "__main__":
    rospy.init_node('calibration_publisher')
    image_topic = "/usb_cam/image_raw"





    rospy.Subscriber(image_topic, Image, image_callback)

    print("STARTED SUBSCRIBER!")

    rospy.spin()