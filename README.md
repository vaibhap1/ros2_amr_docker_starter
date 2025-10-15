# ROS 2 AMR Docker Starter (macOS-ready)

A batteries-included, **Dockerized** ROS 2 Humble starter focused on **AMR (Autonomous Mobile Robots)** workflows.
It uses a **browser-based desktop (noVNC)** so you can run **RViz** and **Gazebo** entirely inside Docker on macOS.

## What you get
- `docker-compose.yml` with two services:
  - `sim`: GUI desktop (noVNC) image for RViz, Gazebo, rqt, etc. (http://localhost:8080)
  - `dev`: headless shell for building & CLI tools
- A ready `ros2_ws` colcon workspace with example packages:
  - `amr_control`: simple teleop-like publisher to drive a square
  - `amr_tasks`: Nav2 action client to send navigation goals
  - `amr_bringup`: launch files to wire up your nodes
- Scripts to install TurtleBot3 + Nav2 + SLAM, build the workspace, and launch sim

> Default robot: `TURTLEBOT3_MODEL=burger`

---

## 0) Prereqs
- Install **Docker Desktop** for Mac.
- Allocate at least **4 CPU / 6–8GB RAM** to Docker. More helps Gazebo.
- Optional (faster startup): pre-pull images
  ```bash
  docker pull ghcr.io/tiryoh/ros2-desktop-vnc:humble
  docker pull osrf/ros:humble-desktop
  ```

## 1) Start containers
From this folder:
```bash
docker compose up -d
```

## 2) Enter GUI Desktop (noVNC)
Open http://localhost:8080 in your browser. Password (if prompted): `vncpassword`

Open a terminal inside that web desktop (LXDE menu → Accessories → LXTerminal), then run:
```bash
bash /root/scripts/01_install_tb3_nav2.sh
bash /root/scripts/02_build.sh
```

## 3) Run Simulation
In the same container terminal:
```bash
bash /root/scripts/03_sim_world.sh
```
This launches Gazebo with TurtleBot3 in an empty world. In another terminal within the same desktop, you can open RViz or run SLAM/Nav2.

## 4) Run SLAM or Nav2
- SLAM (build a map while driving):
  ```bash
  bash /root/scripts/05_slam.sh
  ```
- Nav2 bringup (requires a map, or use sample configs):
  ```bash
  bash /root/scripts/04_rviz_nav2.sh
  ```

## 5) Try your nodes
In a new terminal inside the desktop:
```bash
source /root/ros2_ws/install/setup.bash
ros2 run amr_control move_square
```
Or send a Nav2 goal programmatically:
```bash
ros2 run amr_tasks send_goal
```

---

## Milestone Path (Approach 3)
1. **M1 – Move robot programmatically**: Use `amr_control/move_square.py` to publish `Twist` to `/cmd_vel` in sim.
2. **M2 – Sense & visualize**: Visualize LiDAR in RViz; echo odometry and TF frames.
3. **M3 – SLAM**: Build a map via SLAM Toolbox or Cartographer in sim.
4. **M4 – Navigation**: Bring up Nav2, set initial pose, send goals via GUI and via `amr_tasks/send_goal.py`.
5. **M5 – Behavior & params**: Tweak planner/controller params (DWB, costmaps), add simple Behavior Tree edits.
6. **M6 – Multi-robot (stretch)**: Namespaces + multiple TB3 in Gazebo; coordinate goals from a central node.

---

## Tips
- If Gazebo is slow, lower GUI resolution: set `RESOLUTION=1280x720` in compose and `docker compose up -d` again.
- All code (your packages) live under `ros2_ws/src`. Rebuild with:
  ```bash
  docker exec -it ros2_dev bash -lc "source /opt/ros/humble/setup.bash && cd /root/ros2_ws && colcon build --symlink-install"
  ```
- To attach a shell:
  ```bash
  docker exec -it ros2_sim_vnc bash
  docker exec -it ros2_dev bash
  ```