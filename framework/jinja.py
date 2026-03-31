'''
    some key concepts of flask 
    1. Variable Rule
    2. Jinja 2 template Engine use
        {{..}} are used for printing output in the html
        {%..%} is used for writing loops and condition statements
        {#..#} is used for writing comments 
    
    3. Dynamic URL building
'''





#importing the flask module
from flask import Flask, render_template, request  # render_template is used for integrating with .html files



# creating the object of the Flask class
# WSGI APPLICATION
app = Flask(__name__)



# these routes are working as a address for the webpages of the webapp

@app.route("/") # "/" will connect the main page to the rout
def welcome():  # when someone will visit the main page, this function will run
    return "welcome the flask web app!"

@app.route("/contacts")
def contacts():
    return "welcome to the contacts page!, this is the new one"


'''
    this route will have a html page integrated with
    our webapp through render_template class
'''
@app.route("/html")
def html_page():
    return render_template("index.html")


# variable Rule
@app.route("/success/<int: score>")
def success(score): 
    result = ""
    if score >= 50:
        result = "PASSED"
    else:
        result = "FAILED"

    return  render_template("results.html", results = result)



@app.route("/successresult/<int: score>")
def success(score): 
    result = ""
    if score >= 50:
        result = "PASSED"
    else:
        result = "FAILED"

    return  render_template("results.html", results = result)






# this method can stop the file from runing implicitly after importing in another file
if __name__ == "__main__":
    # debug parameter will automatically restart the server if we make any changes
    app.run(debug= True)