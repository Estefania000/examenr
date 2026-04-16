categories = []
id_counter = 1

def create(data):
    global id_counter
    category = {
        "id": id_counter,
        "nombre": data["nombre"]
    }
    id_counter += 1
    categories.append(category)
    return category