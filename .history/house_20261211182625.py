name = input("What's your name?")

match name:
    case "Harry":
        print("Gryffindor")
    case "Hermione": 
        print("Gryffindor")
    case "Ron":
    case "Draco":
        print("Slytherin")

    case _:
      print("Who?")           