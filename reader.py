class Reader:
    def getAllNotes(self):
        try:
            with open("notes.txt", "r", encoding="utf-8") as file:
                return file.readlines()
        except FileNotFoundError:
            return []