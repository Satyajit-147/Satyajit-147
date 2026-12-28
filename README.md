<p align="center">
  <img src="./night-banner.svg" width="100%" alt="Hi, I'm Satyajit | robotics & physical AI"/>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=9FD3FF&center=true&vCenter=true&width=640&lines=Robotics+%26+Physical+AI;Making+robot+arms+learn+from+demos;Teaching+a+humanoid+to+walk+blind;RL+agents+that+figure+it+out+themselves;ROS+2+%E2%80%A2+LeRobot+%E2%80%A2+PyTorch" alt="Typing SVG"/>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/satyajit06/"><img src="https://img.shields.io/badge/LinkedIn-0a1626?style=for-the-badge&logo=linkedin&logoColor=9fd3ff"/></a>
  <a href="mailto:satyajitgr9@gmail.com"><img src="https://img.shields.io/badge/Email-0a1626?style=for-the-badge&logo=gmail&logoColor=9fd3ff"/></a>
  <a href="https://github.com/Satyajit-147/Satyajit-147/blob/main/Satyajit_S_Resume.pdf"><img src="https://img.shields.io/badge/Resume-0a1626?style=for-the-badge&logo=readthedocs&logoColor=9fd3ff"/></a>
</p>

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=About+Me" alt="About Me"/>

Third-year **Computer Science** student at the **Indian Institute of Information Technology, Design and Manufacturing Kancheepuram (IIITDM Kancheepuram)**, and I spend most of my time convincing robots to do things. Some days that's an arm learning a task from a handful of human demos, some days it's an RL agent crashing into maze walls until it stops crashing into maze walls.

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=What+Drives+Me" alt="What Drives Me"/>

**Robotics and physical AI.** Language models got smart in a text box; I want that kind of intelligence in things with motors, grippers and LiDARs that have to deal with gravity, friction and the real world. The bit I chase most is generalisation: a robot that learns from a few demos and still copes when you move the cup.

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=Featured+Projects" alt="Featured Projects"/>

<table>
  <tr>
    <td colspan="2" valign="top">
      <h4><a href="https://github.com/Satyajit-147/g1-blind-walking">🦿 Blind Humanoid Walking (Unitree G1)</a></h4>
      <b>A humanoid that walks on what it can feel</b>
      <p align="center"><a href="https://github.com/Satyajit-147/g1-blind-walking"><img src="https://github.com/Satyajit-147/g1-blind-walking/raw/main/docs/media/g1_walk_demo.gif" width="80%" alt="Unitree G1 walking in the deployment simulator"/></a></p>
      <p>A PPO walking policy for the Unitree G1 that uses only the robot's own IMU and joint encoders, exported to ONNX and tested unchanged in two simulators it never trained in.</p>
      <b>Highlights</b>
      <ul>
        <li>100% survival over 20 s on flat, rough and 10° slopes, with sensor noise, 0 to 20 ms delay and low friction</li>
        <li>Recovers from 1.5 m/s pushes in both MuJoCo and PyBullet</li>
        <li>Ablation: without domain randomization, turning error grows 4.5× under noise and delay (1.2× with it)</li>
      </ul>
      <b>Tech Stack:</b> mjlab (MuJoCo Warp), RSL-RL PPO, asymmetric actor-critic, ONNX, MuJoCo, PyBullet
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🦾 VLA-Based Bimanual Collaborative Stacking</h4>
      <b>Two arms, one stack</b>
      <p>A pair of SO-101 arms working together to stack objects, driven by vision-language-action policies trained on teleoperated demos in LeRobot.</p>
      <b>Highlights</b>
      <ul>
        <li>Collected expert demonstration datasets through teleoperation</li>
        <li>Trained and pitted ACT, SmolVLA, π0 and GR00T against each other</li>
        <li>Ran on real hardware, not just in sim</li>
      </ul>
      <b>Tech Stack:</b> LeRobot, PyTorch, ACT, SmolVLA, π0, GR00T
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Satyajit-147/TD3-AutoNav">🧭 TD3-AutoNav</a></h4>
      <b>A TurtleBot that learned mazes on its own</b>
      <p>A TD3 agent that drives a TurtleBot3 through Gazebo mazes using only LiDAR scans and where the goal is relative to it.</p>
      <b>Highlights</b>
      <ul>
        <li>BFS geodesic reward shaping so it stops hugging dead ends</li>
        <li>Trained on one maze, handles layouts it has never seen</li>
        <li>~98% success on the training map</li>
      </ul>
      <b>Tech Stack:</b> ROS 2 Humble, Gazebo, Stable-Baselines3, Gymnasium
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Satyajit-147/cartesian-control-for-5-DOF-manipulator">🕹️ Cartesian Control for a 5-DOF Manipulator</a></h4>
      <b>Drive the tool, not the joints</b>
      <p>Real-time Cartesian teleoperation of a custom 5-DOF arm: keyboard twists go through MoveIt Servo, which solves the inverse kinematics on the fly.</p>
      <b>Highlights</b>
      <ul>
        <li>MoveIt Servo streaming joint commands at 100 Hz through ros2_control</li>
        <li>Bridge nodes that pass commands and joint feedback to the real motors</li>
        <li>Custom URDF exported from CAD, with a four-bar gripper model</li>
      </ul>
      <b>Tech Stack:</b> ROS 2 Humble, MoveIt 2, MoveIt Servo, ros2_control
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Satyajit-147/VizDoom">🎮 RL QA Tester (ViZDoom)</a> <sub>ongoing</sub></h4>
      <b>An agent that plays Doom levels to find their bugs</b>
      <p>A team project, still in progress: an RL tester explores generated levels with planted bugs, and its reports are checked against a hidden answer key.</p>
      <b>Status</b>
      <ul>
        <li>Level generator and automatic bug checks in place</li>
        <li>Training and evaluation of the RL tester in progress</li>
      </ul>
      <b>Tech Stack:</b> ViZDoom, Gymnasium, PyTorch, PPO
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Satyajit-147/grayscale2rgb">🎨 grayscale2rgb</a></h4>
      <b>Diffusion brings old faces back to colour</b>
      <p>Colourises grayscale face images with a Denoising Diffusion Probabilistic Model and a custom UNet conditioned on the grayscale input.</p>
      <b>Highlights</b>
      <ul>
        <li>Classifier-free guidance during sampling for richer colour</li>
        <li>Pretrained checkpoint and a notebook to try it locally</li>
      </ul>
      <b>Tech Stack:</b> PyTorch, DDPM, UNet
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/Satyajit-147/stable-diffusion">🖼️ Stable Diffusion from Scratch</a></h4>
      <b>Text to image, one module at a time</b>
      <p>A PyTorch implementation of the Stable Diffusion v1.5 architecture, written module by module and run with the pretrained v1.5 weights.</p>
      <b>Highlights</b>
      <ul>
        <li>VAE encoder and decoder, CLIP text encoder and conditional UNet implemented by hand</li>
        <li>DDPM sampler and a notebook for text-to-image generation</li>
      </ul>
      <b>Tech Stack:</b> PyTorch, DDPM, CLIP, VAE
    </td>
  </tr>
</table>

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=Tech+Stack" alt="Tech Stack"/>

<h4 align="center">Robotics & Simulation</h4>
<table align="center">
  <tr>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=ros" width="48" height="48" alt="ROS 2"/><br/><sub>ROS 2</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/MoveIt_2-0a1626?style=flat-square&logo=ros&logoColor=9fd3ff" height="22"/><br/><sub>Motion Planning</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/Nav2-0a1626?style=flat-square&logo=ros&logoColor=9fd3ff" height="22"/><br/><sub>Navigation</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/Gazebo-0a1626?style=flat-square&logoColor=9fd3ff" height="22"/><br/><sub>Simulation</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/MuJoCo-0a1626?style=flat-square" height="22"/><br/><sub>Physics Sim</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/LeRobot-0a1626?style=flat-square&logo=huggingface&logoColor=9fd3ff" height="22"/><br/><sub>Robot Learning</sub></td>
  </tr>
</table>

<h4 align="center">AI & Computer Vision</h4>
<table align="center">
  <tr>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=pytorch" width="48" height="48" alt="PyTorch"/><br/><sub>PyTorch</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=tensorflow" width="48" height="48" alt="TensorFlow"/><br/><sub>TensorFlow</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=opencv" width="48" height="48" alt="OpenCV"/><br/><sub>OpenCV</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=sklearn" width="48" height="48" alt="scikit-learn"/><br/><sub>scikit-learn</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/SB3-0a1626?style=flat-square" height="22"/><br/><sub>Stable-Baselines3</sub></td>
    <td align="center" width="96"><img src="https://img.shields.io/badge/YOLO-0a1626?style=flat-square" height="22"/><br/><sub>Detection</sub></td>
  </tr>
</table>

<h4 align="center">Languages & Tools</h4>
<table align="center">
  <tr>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=py" width="48" height="48" alt="Python"/><br/><sub>Python</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=cpp" width="48" height="48" alt="C++"/><br/><sub>C++</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=c" width="48" height="48" alt="C"/><br/><sub>C</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=linux" width="48" height="48" alt="Linux"/><br/><sub>Linux</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=docker" width="48" height="48" alt="Docker"/><br/><sub>Docker</sub></td>
    <td align="center" width="96"><img src="https://skillicons.dev/icons?i=git" width="48" height="48" alt="Git"/><br/><sub>Git</sub></td>
  </tr>
</table>

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=GitHub+Analytics" alt="GitHub Analytics"/>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=Satyajit-147&hide_border=true&background=0a1626&ring=3d8fd1&fire=9fd3ff&currStreakLabel=9fd3ff&sideLabels=cfe8ff&dates=7f9bb8&currStreakNum=f2f8ff&sideNums=f2f8ff&stroke=12304d" width="70%"/>
</p>

<!--
  More stats cards: create .github/workflows/summary-cards.yml, run it once from the Actions tab,
  then delete this comment's opening and closing lines.
<p align="center">
  <img src="./profile-summary-card-output/github_dark/0-profile-details.svg" width="100%"/>
</p>
<p align="center">
  <img src="./profile-summary-card-output/github_dark/3-stats.svg" height="180"/>
  <img src="./profile-summary-card-output/github_dark/2-most-commit-language.svg" height="180"/>
</p>
-->

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=Current+Focus+%26+Interests" alt="Current Focus & Interests"/>

```python
satyajit = {
    "studying":      "B.Tech CSE @ IIITDM Kancheepuram",
    "obsessed_with": ["Physical AI", "Robotic Manipulation", "Imitation Learning",
                      "Vision-Language-Action Models", "Reinforcement Learning", "World Models"],
    "building_with": ["ROS 2", "MoveIt 2", "LeRobot", "PyTorch", "Gazebo", "MuJoCo", "PyBullet"],
    "open_to":       "robotics internships and research collabs"
}
```

<img src="https://readme-typing-svg.demolab.com?font=Righteous&size=32&duration=1400&pause=60000&color=9FD3FF&vCenter=true&repeat=false&width=700&height=50&lines=Beyond+Code" alt="Beyond Code"/>

Always up for talking robots, RL papers, or anything with a motor in it. If you're working on robot learning, or just have a cool robot video, send it my way.

<p align="center">
  <a href="https://www.linkedin.com/in/satyajit06/"><img src="https://img.shields.io/badge/LinkedIn-0a1626?style=for-the-badge&logo=linkedin&logoColor=9fd3ff"/></a>
  <a href="mailto:satyajitgr9@gmail.com"><img src="https://img.shields.io/badge/Email-0a1626?style=for-the-badge&logo=gmail&logoColor=9fd3ff"/></a>

<p align="center">
  <img src="./night-footer.svg" width="100%" alt="thanks for stopping by"/>
</p>
