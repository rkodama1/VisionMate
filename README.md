# VisionMate
VisionMate is a device that is intended to assist visually impaired individuals with shopping at a grocery store. The device uses a fanny pack to carry the hardware, a camera and ultrasonic sensor as inputs, and a buzzer and vibrator as outputs. \
__This project was completed with group members as a part of the FSE 100 course at ASU.__ \
Pictures of the product can be found in the images folder. 

## Technologies
- Raspberry Pi
- Ultrasonic Sensor
- Camera
- Buzzer, Vibrator
- Python
- Ultralytics (YOLO)

## Functionality
The camera is used to recognize the object while the ultrasonic sensor determines how far away from the object VisionMate is. If the camera recognizes the object and the ultrasonic sensor determines that the object is within a 0.25 to 3 feet, the vibrator will activate. If the object is between 0.25 and 1.5 feet and in the cameras view, the buzzer will activate as well. Otherwise, both the buzzer and vibrator remain off.

## Observed Limitations
- Object detection is based solely on YOLO, which leads to occasional inaccurate results.
- Ultrasonic sensor measures the distance from the nearest object, not the distance from our targeted object.
- Cannot look for two different objects at once.
- The object that you want to identify must be manually inputted into the code for comparison.

## Potential Improvements
- Add a list of objects instead of just one, and check objects off the list on command.
- Include more data sets for other objects.
- Find a way to more accurately determine distance between VisionMate and object.
