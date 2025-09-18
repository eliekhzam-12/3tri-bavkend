from flask import flask 
app = flask(__name__)
@app.route('/')
def hello _world():
    return 'hello, world!'
if__name__=='__main__':
    app.run(debug=true)
