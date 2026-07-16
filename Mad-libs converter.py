#Mad-libs converter
print("Welcome to the Mad Libs Converter! Please provide the following words to create your story.")
Person = input("Enter a person's name: ")
Occupation = input("Enter an occupation: ")
Number = input("Enter a number: ")
Adjective = input("Enter an adjective: ")
Animal = input("Enter an animal: ")
Random = input("Enter a random object: ")
Place = input("Enter a place: ")
Celebrity = input("Enter a celebrity: ")
Verb = input("Enter a verb ending in '-ing': ")
Color = input("Enter a color: ")
Food = input("Enter a food: ")
Silly = input("Enter a silly word: ")
Animals = input("Enter an animal (plural): ")
Exclamation = input("Enter an exclamation: ")
Emotion = input("Enter an emotion: ")
Superpower = input("Enter a superpower: ")
print("\nGreat! Now let's choose a story template.")
c = int(input("Choose a story template (1 or 2): "))
if c == 1:
      print( f'''
      One Monday morning, {Person}, woke up as a {Occupation} with exactly {Number} minutes to get ready. Everything seemed perfectly {Adjective} until a {Animal} burst through the window carrying a {Random}.
      Without saying a word, the animal pointed dramatically toward {Place}.Curiosity won.
      Upon arriving, {Person} discovered a giant mountain made entirely of {Food}. Standing at the summit was {Celebrity}, who was busy {Verb} while wearing a {Color} spacesuit.
      "I've been waiting for you!" shouted the celebrity. "Only someone with the power of {Superpower} can stop the evil Professor {Silly }!"
      Before anyone could ask questions, the mountain started shaking. Thousands of tiny {Animals} rolled downhill like furry bowling balls.
      "{Exclamation}!" yelled {Person}, feeling incredibly {Emotion}.
      Thinking quickly, they grabbed the {Random} and activated their legendary ability: {Superpower}.
      There was a blinding flash.
      Silence.
      The mountain turned into a giant {Food} buffet, Professor {Silly} became a professional llama hairstylist, and everyone agreed never to mention the incident again.
      To this day, if you visit {Place} on a Tuesday while wearing a {Color} hat, you might hear someone whisper:
      "Never underestimate a {Occupation} with a {Random}."
      The End. 🌟
      ''')
if c == 2:
      print(f'''
            One sunny morning, {Person}, a {Adjective} {Occupation}, discovered a mysterious {Color} {Random} hidden behind their house. 
            Curious, they picked it up and were instantly teleported to {Place}.There, {Number} {Animals} were chasing a frightened {Animal} while trying to
            {Verb} a giant bowl of {Food}. The whole scene was completely {Silly}.
            Without thinking twice, {Person} used their incredible power of {Superpower}.
            In seconds, everything became peaceful, and the {Animal} was finally safe.
            Everyone was filled with {Emotion}. The {Animals} thanked {Person} by giving them a lifetime supply of {Food} and a shiny {Color} medal made from the magical {Random}.
            From that day on, {Person} became the greatest {Occupation} the world had ever seen, and every {Animal} lived happily ever after.
            The End. 🌟
            ''')
print("Thank you for playing the Mad Libs Converter! We hope you enjoyed your story!")
      