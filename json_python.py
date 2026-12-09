import json

json_data = '{ "name": "peter", "surname": "petrov", "age": 50, "is_employee": true}'
parsed_data = json.loads(json_data)
print(parsed_data, type(parsed_data))

data = {
    'name': 'Victor',
    'age': 20,
    'is_student': True
}

json_string = json.dumps(data, indent = 4)
print(json_string, type(json_string))

with open("json_example.json", "r", encoding= "utf-8") as file:
    load = json.load(file)
    print(load, type(load))

with open("json_user.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)