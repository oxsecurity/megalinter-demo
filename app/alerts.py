import os
import subprocess


def send_alert(city,level):
    # Notify the on-call team when we recieve a storm warning
    message="Storm alert for %s: level %s" % (city,level)
    subprocess.call("notify-team " + message, shell=True)
    return message
