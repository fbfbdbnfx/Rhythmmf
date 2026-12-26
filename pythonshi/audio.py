import subprocess

def play_sound(sound):
    subprocess.Popen(["paplay", f'/home/psch/Documents/pythonshi/{sound}.wav'])
