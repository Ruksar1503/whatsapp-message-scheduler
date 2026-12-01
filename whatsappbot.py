import pywhatkit
from datetime import datetime

now = datetime.now()

mobile = input("Enter Mobile No of Receiver: ")
message = input("Enter Message you wanna send: ")

hour = int(input("Enter hour (0-23): "))
minute = int(input("Enter minute (0-59): "))

pywhatkit.sendwhatmsg(mobile, message, hour, minute)
