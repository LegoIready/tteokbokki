from datetime import datetime
from pathlib import Path

speakers = ["Chị", "Em"]

if __name__ == "__main__":
    date = datetime.now()
    directory = Path("logs")
    directory.mkdir(exist_ok=True)
    filename = directory / (date.strftime("%Y-%m-%d") + ".log")
    with filename.open(mode='a', buffering=1) as log:
        log.write(date.strftime("%X") + "\n\n")
        speaker = False
        continuing = False
        while True:
            prefix = speakers[speaker] + ": "
            dialogue = input(prefix)
            if dialogue == "exit":
                break
            if dialogue != "":
                log.write((prefix if not continuing else "\t") + dialogue + "\n\n")
                continuing = False
            else:
                continuing = True
            speaker = not speaker
            print("")
