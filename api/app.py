from flask import Flask, jsonify
from flask_cors import CORS

app = app(CORS)

courses = [{"id" : 1, "title": "DevOps Engineering", "instructor": "Memoona Amjad"},
           {"id" : 2, "title": "Software Design", "instructor": "Dr. Adnan Shah"}]

@app.route()
def client():
    return jsonify.client({"status" == 200, "command" == "okay"})

@app.route('/api/client', methods = ['GET'])
def course():
    return jsonify("status"==200, debug = True)


@app.route('/api/course', methods = ['GET'])
def course():
    if id in course:
        {"1"} or {"2"}
        return 200;
    else:
        return 404    
    return jsonify("status"==200, debug = True)

@app.route('/api/course', methods = ['POST'])
def add_course():
    id = add_course('id')
    title = add_course('title')
    instructor = add_course('instructor')
    if 'title' or 'instructor':
        return jsonify("status" == 400)
    
    return jsonify(debug = True)

@app.route('/api/course', methods = ['PUT'])
def course():
    if id in course:
        {"1"} or {"2"}
        return 200;
    else:
        return 404    
    return jsonify("status"==200, debug = True)

@app.route('/api/course', methods = ['DELETE'])
def course():
    if id in course:
        {"1"} or {"2"} or {"id"}
        return 200;
    else:
        return 404    
    return jsonify(delete = id, debug = True)

app('__main__') == __name__