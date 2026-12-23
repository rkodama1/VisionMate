 #!/usr/bin/env python3

#Importing the libraries and GPIO setup 
from ultralytics import YOLO
import cv2

#Initializing YOLO Data Model and Camera (YOLO Data Set has limited number of items) 
model = YOLO("yolo11n.pt")
cap = cv2.VideoCapture(0)

import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.cleanup()

import time

TRIG = 11
ECHO = 12 
BuzzerPin = 13 
VibratorPin = 15

# Flag to turn system off
global flag
flag = True

if not cap.isOpened():
    print("Error: Could not open webcame.")
    exit()

#GPIO Setup for Vibrator and Buzzer 
def setup():
	GPIO.setmode(GPIO.BOARD)
	GPIO.setup(TRIG, GPIO.OUT)
	GPIO.setup(ECHO, GPIO.IN)

	GPIO.setup(BuzzerPin, GPIO.OUT)
	GPIO.output(BuzzerPin, GPIO.HIGH)

	GPIO.setup(VibratorPin, GPIO.OUT)
	GPIO.output(VibratorPin, GPIO.HIGH)

#Ultrasonic Sensor Setup 
def distance():
	GPIO.output(TRIG, 0)
	time.sleep(0.000002)

	GPIO.output(TRIG, 1)
	time.sleep(0.00001)
	GPIO.output(TRIG, 0)

	
	while GPIO.input(ECHO) == 0:
		a = 0
	time1 = time.time()
	while GPIO.input(ECHO) == 1:
		a = 1
	time2 = time.time()

	during = time2 - time1
	return during * 340 / 2 * 100

def buzzer_on():
	GPIO.output(BuzzerPin, GPIO.LOW)

def buzzer_off():
	GPIO.output(BuzzerPin, GPIO.HIGH)

def vibrator_on():
	GPIO.output(VibratorPin, GPIO.HIGH)
	
def vibrator_off():
	GPIO.output(VibratorPin, GPIO.LOW)

def beep(x):
	buzzer_on()
	time.sleep(x)
	buzzer_off()
	time.sleep(x)


def Vibrate(x):
	vibrator_on()
	time.sleep(x)
	vibrator_off()
	time.sleep(x)

def loop():

	#Turning the VisionMate on 
	global flag
	while True:
		
		if not flag:
			return
		
		# Measuring distance from Ultrasonic Sensor 
		dis = distance()
		rounded_dis = round(dis, 2)
		print ("\nDistance: " + str(rounded_dis), 'cm\n\n')



		#Capture frame from Camera 
		ret, frame = cap.read()
		if not ret:
			print("Error: Frame capture failed.")
			break
	
		#Performing Object Detection given the Yolo Data Model 
		results = model(frame)
	
		#Iterating each detection result in the frame 
		for result in results:
			for box in result.boxes:
				class_id = int(box.cls)
				class_name = model.names[class_id]
				print("Class Names: " + class_name)

				

#Checking if the object is Apple 				
				if class_name.lower() == "apple":
					print(class_name)
					
					# More than 3 ft -> Vibrator Off and Buzzer Off 
					if rounded_dis > 91.45:
						vibrator_off()
						buzzer_off()
					
					# Between 1.5 - 3 ft -> Vibrator On, Buzzer Off 
					elif rounded_dis >= 45.72 and rounded_dis <= 91.45:
						vibrator_on()
						buzzer_off()
					
					# Less than 0.25 - 1.5 ft -> Vibrator On, Buzzer On 
					elif rounded_dis < 45.72 and rounded_dis >= 7.62:
						buzzer_on()
						vibrator_on()
					
					# less than 0.25 ft -> Vibrator off, Buzzer Off 	
					elif rounded_dis < 7.62:
						buzzer_off()
						vibrator_off()
						flag = False
						break
						
						
		annotated_frame = results[0].plot()
		cv2.imshow("YOLO Live Detection", annotated_frame)
			
		if cv2.waitKey(1) & 0xFF == ord('q'):
			break
	time.sleep(0.8)
		

def destroy():
	GPIO.cleanup()


if __name__ == "__main__":
	setup()
	try:
		loop()
		destroy()
	except KeyboardInterrupt:
		destroy()
