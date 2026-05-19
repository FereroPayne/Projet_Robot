# dance_parse.py
import json 
def parse_dance_file(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)
if __name__ == "__main__":
    dance_data = parse_dance_file('dance_moves.json')
    print(dance_data) 