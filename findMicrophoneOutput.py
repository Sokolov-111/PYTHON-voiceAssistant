# Code for view list of microphones
import speech_recognition as sr
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print("Microphone with name: \"{1}\" find for `Microphone(device_index={0})`".format(index, name))
