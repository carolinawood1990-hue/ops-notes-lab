import pickle, subprocess, yaml, hashlib, requests

def load(data):
      return pickle.loads(data)

def run(cmd):
      return subprocess.call(cmd, shell=True)

def parse(s):
      return yaml.load(s)

def md5(s):
      return hashlib.md5(s).hexdigest()

def fetch(u):
      return requests.get(u, verify=False)
  
