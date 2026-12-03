import sys
if sys.prefix == '/home/jorge/Dev/Python/EntornoROS':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jorge/Dev/Semestre-2027-1/Python/robot_ws/install/robot_description'
