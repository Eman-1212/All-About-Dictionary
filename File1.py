student_data = {
    "id1":{
        "name":["sara"],
        "class":["V"],
        "subject":["English, Maths, Science"]
    },
        "id2":{
        "name":["david"],
        "class":["V"],
        "subject":["English, Maths, Science"]
    },
        "id3":{
        "name":["sara"],
        "class":["V"],
        "subject":["English, Maths, Science"]
    },
        "id4":{
        "name":["eman"],
        "class":["V"],
        "subject":["English, Maths, Science"]
    },
}

result = {}
for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)