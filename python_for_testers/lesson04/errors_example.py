def print_message(message):
    try:
        print(message + " -OK")
    except Exception as e:
        print("There was an error see details:",e)

print_message(22)