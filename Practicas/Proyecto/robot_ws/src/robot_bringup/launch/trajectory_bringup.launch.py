#!/usr/bin/env python3
"""
trajectory_bringup.launch.py
----------------------------
Launch file que levanta el sistema completo para mover el robot con
trayectorias calculadas por cinemática:

  1. robot_state_publisher : publica el modelo (URDF) y las transformadas (TF).
  2. rviz2                 : visualizador, cargado con una configuración guardada.
  3. trajectory_publisher  : nodo de cinemática (robot_kinematics) que recibe metas
                             y publica las trayectorias de las juntas.
  4. robot_hardware        : nodo del paquete robot_hardware, que se encarga del
                             robot físico (hardware).

A diferencia de rviz_bringup.launch.py, aquí no hay sliders: el movimiento lo
genera el nodo de cinemática a partir de una meta (clic en RViz o /goals_twist).
"""
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python import get_package_share_directory
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
  """Construye y devuelve la descripción de lanzamiento (nodos a ejecutar)."""

  # ---- Rutas de archivos
  # Ruta del paquete robot_description
  description_path = get_package_share_directory(
    "robot_description"
  )
  # Rutas de urdf y rviz conf
  urdf_path = description_path + "/urdf/robot_rrr.urdf"
  rviz_path = description_path + "/rviz/rviz.conf.rviz"

  # ---- Modelo del robot
  # URDF como xacro
  # Se procesa con el comando xacro y el resultado se entrega como
  # el parámetro "robot_description" (tipo texto)
  urdf_xacro  = Command(["xacro ", urdf_path])
  # Modelo URDF como parámetro
  urdf_param = {"robot_description":
                ParameterValue(urdf_xacro, value_type=str)}

  # ---- Nodos

  # Rviz
  rviz_node = Node(
    package="rviz2",
    executable="rviz2",
    arguments=["-d", rviz_path]
  )
  # Robot description (publica urdf)
  # Con el URDF y /joint_states calcula y publica las TF de cada eslabón
  robot_description_node = Node(
    package="robot_state_publisher",
    executable="robot_state_publisher",
    parameters=[urdf_param]
  )
  # Nodo de cinemática
  # Ejecuta el nodo de robot_trajectory_publisher.py: recibe la meta
  # (/clicked_point o /goals_twist) y publica la trayectoria en /joint_states_goals
  kinematics_node = Node(
    package="robot_kinematics",
    executable="trajectory_publisher"
  )
  # Nodo de hardware
  # Nodo del paquete robot_hardware (no incluido en esta documentación)
  hardware_node = Node(
    package="robot_hardware",
    executable="robot_hardware"
  )

  # Lista de nodos que se lanzan al ejecutar el launch file
  launch_description = LaunchDescription([
    rviz_node, robot_description_node,
    kinematics_node, hardware_node
  ])
  return launch_description