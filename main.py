import subprocess
import time

# list1=[subprocess.run("nmcli connection show", shell=True, capture_output=True).split("\n")]

# gets stdout (no extra info), converts from bytes to str, splits at newlines
def conn_status():
    wifilist=str(subprocess.run(["nmcli","connection","show","--active"], capture_output=True).stdout).split("\\n")

    # remove the name-table headers
    wifilist.pop(0)
    
    # filter thru the now 0th element to get the first word (name of wifi)
    name=""
    for i in wifilist[0]:
        if i != " ":
            name+=i
        else:
            break

    print(name)

def cronny():
    '''
    DEF: simple cron job to check connectivity every x amount of seconds, 
         shorter interval means more processing power but more accurate'''
    
    pass

def run():

    # start cron job while program active
    while True:
        cronny()
        time.sleep(1)