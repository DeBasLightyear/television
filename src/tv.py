from enum import StrEnum
import os
import shlex
import subprocess


class Channel(StrEnum):
    NPO1 = "NPO1"
    NPO2 = "NPO2"
    NPO3 = "NPO3"


CHANNEL_URLS = {
    Channel.NPO1: "https://npo.nl/start/live/npo1",
    Channel.NPO2: "https://npo.nl/start/live/npo2",
    Channel.NPO3: "https://npo.nl/start/live/npo3",
}


def open_channel(channel: Channel):
    url = CHANNEL_URLS[channel]
    chromium_bin = os.getenv("CHROMIUM_BIN", "chromium")
    chromium_flags = shlex.split(os.getenv("CHROMIUM_FLAGS", ""))
    subprocess.run([chromium_bin, *chromium_flags, f"--app={url}"])
