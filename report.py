import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)


@app.post("/report")
def report():
    cfg = yaml.load(request.data)                       # unsafe YAML load
    out = subprocess.check_output("grep " + request.args["q"] + " /var/log/app.log", shell=True)
    return {"config": cfg, "matches": out.decode()}
