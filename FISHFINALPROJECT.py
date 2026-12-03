import math 

def read_func(file): #Reads values from the CSV file, skipping invalid values
    x_list = [] #Fork Length
    y_list=[] #Weight

    try:
        with open(file, "r", newline="") as file:
            content = csv.reader(file)
        
            next(content) #Skips header
            for row in content:
                try:
                    x=float(row[5]) #Fork length
                    y=float(row[7]) #weight 
                except (ValueError): #Skips non-integers
                    continue
                if x <= 0 or y <= 0: #Skips negative integers
                    continue
                x_list.append(x) 
                y_list.append(y)

    except FileNotFoundError: 
        print("The file does not exist")
            return 


    return x_list,y_list 


def log_data(x): #Taking Log of fork length and weight 

    log_list=[] 
    for i in x: 
        value=math.log[i]
        log_list.append(value)


    
    




