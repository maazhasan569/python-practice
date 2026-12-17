def generateId(db):
    currentIds = len(list(db.items())) + 100
    return currentIds + 1
