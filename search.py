def search(db, name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return db.execute(query)
