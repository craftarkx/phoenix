#Code for Pico here
import random
#Sensor Setup
class sensor:
  def reading(self):
    #Random Values for now
    value = random.randint(-360,360)
    return value
sensor1 = sensor()#Should be temperature to current knowledge will change as project gets more detailed
sensor2 = sensor()#Should be air quality to current knowledge will change as project gets more detailed
sensor3 = sensor()#Should be humidity to current knowledge will change as project gets more detailed
sensor4 = sensor()#Should be x axis to current knowledge will change as project gets more detailed
sensor5 = sensor()#Should be y axis to current knowledge will change as project gets more detailed
sensor6 = sensor()#Should be z axis to current knowledge will change as project gets more detailed
def log():
  #Formatted as: Sensor1,Sensor2,Sensor3,Sensor4.
  for sensor in [sensor1,sensor2,sensor3,sensor4,sensor5,sensor6]:
    logfile += str(i.reading())
  database = open("database.txt","a")
  database.write(logfile)
