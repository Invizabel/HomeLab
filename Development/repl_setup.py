import os

os.mkdir("app")
os.chdir("app")
os.system("sudo apt update && sudo apt install nodejs npm python3-pygments -y")
os.system("git clone https://github.com/Invizabel/repl.it")
os.chdir("repl.it")
os.system("git submodule update --init --recursive")
os.system("npm install coffee-script")
os.ssyetm("npm install -g coffee-script")
os.system("./server.js 8888")
