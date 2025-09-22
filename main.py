from pyscript import document, display

def gen_msg(e):
     name = document.getElementById("nam").value #To get value for name.
     age = document.getElementById("age").value #To get value for age.
     schn = document.getElementById("sch").value #To get value for School Name.
     SP = f'''! - Student Profile - ! \nName: {name} \nAge: {age} \nSchool Name: {schn}
     \r + - Notes - + \n{name} is a student in {schn} who is currently {age} years old. 
     \t All the information was gathered \n\tthrough the usage of input fields \n\tand shown through multiline strings by PyScript.
     '''
     #f to showcase the value put in the variable in the message.
     #\n to move the part of the message to a new line.
     #\t to organize the message more.
     display(SP, target="ScProf") #to display the message once clicked on.


