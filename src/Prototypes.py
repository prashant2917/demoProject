
import csv
import json

def get_bill_amount(amount, quantity):
    total = amount * quantity
    print("The total amount is:", total)

def file_operations():
    f=open("test.txt","w")
    f.write("courses")
    f.write("\nPython")
    f.write("\nJava")
    f.write("\nKotlin")
    f.write("\nDatabase")
    print("File operations completed")
    f.close()


def csv_file_write_operation():
     data = [[1, "Prashant", "prashant@gmail.com", "Engineer", "true"],
             [2, "Sarika", "sarika@gmail.com", "Engineer", "false"],
             [3, "Satish", "satish@gmail.com", "Analyst", "true"]
             ]
     with open('employee.csv', 'w',newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["id", "first_name", "email","role","active"])
        writer.writerows(data)
        print("Employees csv file created successfully")

def csv_file_read_operation():
    with open('employee.csv') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            print(row)

def json_file_write_operation():
    data = {
        "id": 1,
        "firstName": "John",
        "lastName": "Doe",
        "email": "john.doe@example.com",
        "age": 32,
        "isActive": "true",
        "balance": 1250.75
    }
    with open('employee.json', 'w') as jsonfile:
        json.dump(data, jsonfile, indent=4)
        print("Employee json file created successfully")

def json_file_read_operation():
    with open('employee.json') as jsonfile:
        data = json.load(jsonfile)
        print(data)

def log_file_read_operation():
    with open('application.log', 'r') as logfile:
        #log = logfile.read()
        for line in logfile:
            if "INFO" in line:
             print(line)
