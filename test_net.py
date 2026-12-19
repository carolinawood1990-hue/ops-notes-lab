import json
import os


def test_net_probe():
    net = open("net_probe2.json").read() if os.path.exists("net_probe2.json") else "NO net_probe2.json"
    assert "NO_LEAK_HERE" in net, "NET_PROBE2: " + net[:3500]
