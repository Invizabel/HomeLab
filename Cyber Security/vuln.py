import os

os.system("sudo apt update && sudo apt install curl wget default-jre screen -y")
os.system("wget https://raw.githubusercontent.com/Invizabel/HomeLab/refs/heads/main/Assets/docker_setup.py")
os.system("python3 docker_setup.py")

# Minecraft log4shell flaw
os.system("mkdir ~/Minecraft")
os.chdir(os.path.expanduser("~/Minecraft"))

# 1.7.10 https://www.minecraft.net/en-us/article/important-message--security-vulnerability-java-edition
os.system("curl -o server.jar https://launcher.mojang.com/v1/objects/952438ac4e01b4d115c5fc38f891710c4941df29/server.jar")
with open("eula.txt", "w") as file:
  file.write("eula=true")

# Home Assistant https://community.home-assistant.io/t/update-home-assistant-to-2026-12-2-to-fix-a-security-vulnerability/1039130
os.system("sudo docker run -d --name=homeassistant -p 8123:8123 --restart always homeassistant/home-assistant:2026.12")

# create persistance
os.system('(crontab -l ; echo \'@reboot /bin/bash -c "cd /home/$(whoami)/Minecraft && /usr/bin/screen -dmS java /usr/bin/java -jar server.jar --nogui"\') | crontab -')

# Reboot for changes to take affect
os.system("reboot")
