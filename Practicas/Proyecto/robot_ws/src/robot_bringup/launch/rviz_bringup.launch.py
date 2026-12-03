#!/usr/bin/env python3
"""
rviz_bringup.launch.py
----------------------
Launch file que levanta lo necesario para visualizar el robot en RViz y
moverlo manualmente con sliders:

  1. robot_state_publisher      : publica el modelo (URDF) y las transformadas (TF).
  2. joint_state_publisher_gui  : ventana con un slider por junta que publica /joint_states.
  3. rviz2                      : visualizador, cargado con una configuración guardada.

No usa los nodos de trayectoria: el movimiento aquí es manual.
"""
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python import get_package_share_directory
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
  """Construye y devuelve la descripción de lanzamiento (nodos a ejecutar)."""

  # ---- Rutas de archivos
  # Ruta del paquete robot_description (carpeta share dentro de install)
  description_path = get_package_share_directory(
    "robot_description"
  )
  # Rutas de urdf y rviz conf
  # Para probar otra versión del robot, basta con cambiar el nombre del
  # archivo (por ejemplo robot_rrr_2.urdf o robot_rrr_3.urdf)
  urdf_path = description_path + "/urdf/robot_rrr.urdf"
  rviz_path = description_path + "/rviz/rviz.conf.rviz"

  # ---- Modelo del robot
  # URDF como xacro
  # Se ejecuta el comando xacro sobre el archivo; así funciona con URDF
  # simples y con los que usan macros (rrr_2 y rrr_3)
  urdf_xacro  = Command(["xacro ", urdf_path])
  # Modelo URDF como parámetro
  # El resultado se pasa como parámetro "robot_description" (tipo texto)
  urdf_param = {"robot_description":
                ParameterValue(urdf_xacro, value_type=str)}

  # ---- Nodos

  # Rviz
  # Se abre con la configuración guardada (-d) para no configurarlo a mano
  rviz_node = Node(
    package="rviz2",
    executable="rviz2",
    arguments=["-d", rviz_path]
  )
  # Robot description (publica urdf)
  # Con el URDF y los valores de /joint_states calcula y publica las TF
  # de cada eslabón, necesarias para dibujar el robot en RViz
  robot_description_node = Node(
    package="robot_state_publisher",
    executable="robot_state_publisher",
    parameters=[urdf_param]
  )
  # Interfaz gráfica para publicar estado de juntas
  # Muestra un slider por junta (según los límites del URDF) y publica
  # sus valores en /joint_states
  joint_publisher_node = Node(
    package="joint_state_publisher_gui",
    executable="joint_state_publisher_gui"
  )

  # Lista de nodos que se lanzan al ejecutar el launch file
  launch_description = LaunchDescription([
    rviz_node, robot_description_node,
    joint_publisher_node
  ])
  return launch_description