import phonebook

done = False

def input_error(func):
    def inner(params):
        command = func.__name__.removesuffix('_handler')
        command_params = []
        helper_name = command+"_helper"
        if helper_name in globals().keys():
            command_helper = globals()[helper_name]
            command_params = command_helper()
            if len(params) != len(command_params):
                return f"Usage: {command} <" + "> <".join(command_params) + ">"
        else:
            if len(params) > 0:
                return f"Usage: {command}"
        try:
            return func(params)
        except Exception as e:
            return f"Really unexpected error occurred: {e}"
    return inner


@input_error
def hello_handler(params):
    return "Hello, my dear! Have a nice day!"

@input_error
def add_handler(params):
    return phonebook.add_phone(params[0], params[1])

def add_helper():
    return ['name', 'phone']

@input_error
def change_handler(params):
    return phonebook.change_phone(params[0], params[1])

def change_helper():
    return ['name', 'phone']

@input_error
def phone_handler(params):
    return phonebook.get_phone(params[0])

def phone_helper():
    return ['name']

@input_error
def all_handler(params):
    phone_list = ""
    for name, phone in phonebook.all_phones().items():
        phone_list += f"Name: {name}\tphone: {phone}\n"
    return phone_list

@input_error
def exit_handler(params):
    global done
    done = True
    return "Bye!"

@input_error
def close_handler(params):
    return exit_handler(params)

@input_error
def help_handler(params):
    all_commands = [func.replace("_handler", "") for func in globals().keys() if func.endswith("_handler")]
    return "Available comands: " + " ".join(all_commands)


