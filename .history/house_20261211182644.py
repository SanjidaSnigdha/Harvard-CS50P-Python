name = input("What's your name?")

match name:
    case "Harry" | "Her"
        print("Gryffindor")
    case "Hermione": 
        print("Gryffindor")
    case "Draco":
        print("Slytherin")

    case _:
      print("Who?")           