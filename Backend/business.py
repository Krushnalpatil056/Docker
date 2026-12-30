def get_data():

    with open('names.txt') as file:

        names = f.read()

        names = names.split()

        return names