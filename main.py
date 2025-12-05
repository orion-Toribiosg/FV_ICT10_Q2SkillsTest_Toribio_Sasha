from pyscript import document

clubs = { "CAC": { #dictionary within a dictionary for all the options/clubs; each first dict corresponds to an option value inside the index.html dropdownbox
    "name":"Communications and Arts Club", 
    "desc": "A club for writing and literature nerds", 
    "time": "Wed & Fri", 
    "location": "406", 
    "mod": "Ms. Yannis", 
    "number": "26",
    },
    "GLEE": {
    "name":"Glee Club", 
    "desc": "A club for those who want to sing their hearts out", 
    "time": "Mon & Fri", 
    "location": "Music Room", 
    "mod": "Mr. Martin", 
    "number": "30", 
    },
    "SOCSCI":{
    "name":"Social Science Club", 
    "desc": "A club for those who want to debate, learn, and talk about pressing issues in the world", 
    "time": "Thurs", 
    "location": "Room 409", 
    "mod": "Mr. Lim", 
    "number": "25",
    },
    "MATH": {
    "name":"Math Club", 
    "desc": "A club for those who want to compute and solve some problems", 
    "time": "Mon", 
    "location": "Room 404", 
    "mod": "Mr. Gabuya", 
    "number": "20", 
    }, 
    "SCI": {
    "name":"Science Club", 
    "desc": "A club for those who want to do some experiments and learn about the science behind our world", 
    "time": "Tues", 
    "location": "Room 404", 
    "mod": "Ms. Maramag", 
    "number": "15", 
    },
    "BAND": {
    "name":"Band Club", 
    "desc": "A club for those who want to jam it out", 
    "time": "Tues & Weds", 
    "location": "Band Room", 
    "mod": "Mr. Alumno", 
    "number": "30",
    },
    "" : {
    "name":" ", 
    "desc": " ", 
    "time": " ", 
    "location": " ", 
    "mod": " ", 
    "number": " ",
    },
}

#the below code is the event code that does all the computation/work which makes the message that appears
#selected_club gets from the index.html (connected to Dropdownbox in index.html) which is related to the option value of each club (ex: Glee = "GLEE")
#info = clubs.get(selected_club) --- based on what option value is chosen, it gets from the dictionary "clubs" variable
#output is for the messgae
#last line/line 78 is for the execution of the message through the div output1
def show_details(event):
    selected_club = document.getElementById("Dropdownbox").value
    info = clubs.get(selected_club)

    output = f"""
    Name: {info['name']}<br>
    Description: {info['desc']}<br>
    Time: {info['time']}<br>
    Location: {info['location']}<br>
    Moderator: {info['mod']}<br>
    Amount of Members: {info['number']}
    """
    document.getElementById("output1").innerHTML = output