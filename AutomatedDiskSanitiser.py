##########################################################
#
#   Importing required libraries
#
##########################################################
import hashlib  
import sys
import os
import time
import schedule
import smtplib
import ssl
from email.message import EmailMessage

##########################################################
#
#   Function Name :     CalculateCheckSum
#   Input :             FileName
#   Output :            MD5 Checksum
#   Description :       Calculates the MD5 checksum of a file
#                       to identify duplicate files.
#   Date :              03/08/2026
#   Author :            Rucha Hanumant Pawar
#
##########################################################

def CalculateCheckSum(FileName):

    fobj = open(FileName,"rb")       

    hobj = hashlib.md5()

    Buffer = fobj.read(1024)         

    while(len(Buffer)> 0):
        hobj.update(Buffer)
        Buffer = fobj.read(1024)

    fobj.close()

    return hobj.hexdigest()

##########################################################
#
#   Function Name :     FindDuplicate
#   Input :             DirectoryName
#   Output :            Dictionary
#   Description :       Scans the specified directory and
#                       finds duplicate files using their
#                       MD5 checksum values.
#   Date :              03/08/2026
#   Author :            Rucha Hanumant Pawar
#
##########################################################

def FindDuplicate(DirectoryName):

    Ret = False

    Ret = os.path.exists(DirectoryName)

    if(Ret == False):
        print("Path is invalid")
        return 

    Ret = os.path.isdir(DirectoryName)

    if(Ret == False):
        print("It is not a directory")
        return 

    Duplicate = {}

    for FolderName, SubFolder, FileName in os.walk(DirectoryName):

        for fname in FileName:

            fname = os.path.join(FolderName,fname)

            Checksum = CalculateCheckSum(fname)

            if Checksum in Duplicate:
                Duplicate[Checksum].append(fname)    
            else:
                Duplicate[Checksum] = [fname]    

    return Duplicate   

##########################################################
#
#   Function Name :     DeleteDuplicate
#   Input :             Path, LogFilePath, Receiver_email
#   Output :            None
#   Description :       Deletes duplicate files from the
#                       specified directory, creates a log
#                       report and sends it through email.
#   Date :              03/08/2026
#   Author :            Rucha Hanumant Pawar
#
##########################################################

def DeleteDuplicate(Path, LogFilePath, Receiver_email):

    timeStamp = time.ctime()

    Ret = os.path.exists(Path)

    if(Ret == False):
        print("There is no such directory")
        return

    Ret = os.path.isdir(Path)

    if(Ret == False):
        print("It is not a directory")
        return

    if(os.path.exists(LogFilePath) == False):
        os.mkdir(LogFilePath)

    LogFileName = "Log %s.txt" % (time.ctime())
    LogFileName = LogFileName.replace(":", "_")
    LogFileName = LogFileName.replace(" ", "_")

    LogFileName = os.path.join(LogFilePath, LogFileName)

    fobj = open(LogFileName, "w")

    MyDict = FindDuplicate(Path)

    if(MyDict == None):
        fobj.close()
        return

    Result = list(filter(lambda x: len(x) > 1, MyDict.values()))

    Count = 0
    Cnt = 0

    Border = "*" * 40

    fobj.write(Border + "\n")
    fobj.write("Automated Disk Sanitiser Log Report\n")
    fobj.write(Border + "\n")

    for Value in Result:
        for subValue in Value:
            Count += 1

            if Count > 1:
                os.remove(subValue)
                Cnt += 1

        Count = 0

    fobj.write("Total Duplicate Files Deleted : " + str(Cnt) + "\n")
    fobj.write("Execution Time : " + timeStamp + "\n")
    fobj.write("Thank you for using Automated Disk Sanitiser\n")
    fobj.write(Border + "\n")

    fobj.close()

    send_mail(LogFileName, Receiver_email)

##########################################################
#
#   Function Name :     send_mail
#   Input :             file, Receiver_email
#   Output :            None
#   Description :       Sends the generated Disk Sanitiser
#                       log report to the specified email
#                       address using Gmail SMTP server.
#   Date :              03/08/2026
#   Author :            Rucha Hanumant Pawar
#
##########################################################

def send_mail(file, Receiver_email):

    sender_email = ""
    app_password = ""


    subject = "Automation Disk Sanitiser Report"

    body = """Hello,

This email was generated automatically by the Disk Sanitiser System.

Please find the attached log report generated after scanning the selected directory.
The attached report contains the details of duplicate files removed from the selected directory.

Regards,
Disk Sanitiser System
(Automated Email)
"""

    msg = EmailMessage()

    msg["From"] = sender_email
    msg["To"] = Receiver_email
    msg["Subject"] = subject

    msg.set_content(body)

    with open(file, "rb") as f:

        file_data = f.read()
        file_name = file

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )

    context = ssl.create_default_context()

    print("Sender Email :", sender_email)
    print("Receiver Email :", Receiver_email)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:

        smtp.login(sender_email, app_password)

        smtp.send_message(msg)

        print("Log report sent successfully.")


##########################################################
#
#   Function Name :     main
#   Input :             Command Line Arguments
#   Output :            None
#   Description :       Controls the execution of the
#                       Automated Disk Sanitiser. It
#                       validates command-line arguments,
#                       schedules the automation task,
#                       and starts the duplicate file
#                       removal process.
#   Date :              03/08/2026
#   Author :            Rucha Hanumant Pawar
#
##########################################################

def main():

    Border = "-"*70
    print(Border)
    print("---- Automated Disk Sanitiser -----")
    print(Border)

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This script performs the following tasks : ")
            print("1 : Finds duplicate files")
            print("2 : Deletes duplicate files")
            print("3 : Creates a log file")
            print("4 : Sends the log file through email")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Use the automation script as")
            print("ScriptName.py TimeInterval TargetDirectory LogDirectory ReceiverEmail")
            print("TimeInterval : Time interval in seconds")
            print("TargetDirectory : Directory to search for duplicate files")
            print("LogDirectory : Directory where log files will be stored")
            print("ReceiverEmail : Email address to receive the log file")

        else:
            print("Unable to proceed as there is no such option")
            print("Please use --h for help or --u for usage instructions")
    
    elif(len(sys.argv) == 5):

        schedule.every(int(sys.argv[1])).seconds.do(
        DeleteDuplicate, 
        sys.argv[2],
        sys.argv[3],
        sys.argv[4]
    )

        print("Disk Sanitiser started...")
        print("Press Ctrl + C to stop the program.")

        while True:
             schedule.run_pending()
             time.sleep(1)

    else:
        print("Invalid command line arguments")
        print("Use --h for help or --u for usage instructions.")


    print(Border)
    print("------ Thank You for Using Automated Disk Sanitiser ------")
    print(Border)

##########################################################
#
#   Starter of the automation script
#
##########################################################
      
if __name__ == "__main__":
    main()