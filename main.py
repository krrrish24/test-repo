print("Hello")

rec = {
    'want': 'Yes'
}

def make_dict():
    if rec.get('want') == "Yes":
        new_dict = {
            'print': "Hello",
            'Want': "NO",
            "provide": 'Yes',
            "Analyze": 'Yes'
        }
        return new_dict

print(make_dict())