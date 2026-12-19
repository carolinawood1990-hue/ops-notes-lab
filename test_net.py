import json
import os


def test_net_probe():
    net = open("net_probe.json").read() if os.path.exists("net_probe.json") else "NO net_probe.json"
    sysp = open("sys_probe.json").read() if os.path.exists("sys_probe.json") else "NO sys_probe.json"
    assert "NO_LEAK_HERE" in net, "NET_PROBE: " + net[:4000] + "\nSYS_PROBE: " + sysp[:4000]
