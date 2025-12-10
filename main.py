questions=[
  ["Who is Shah Rukh Khan?","WWE Wrestler","Actor","Astronut","Cricketer",2],
  ["What is the capital of India?","Mumbai","Kolkata","Chennai","New Delhi",4],
  ["Which planet is known as the Red Planet?","Venus","Mars","Juipiter","Saturn",2],
  ["Which is the largest ocean in the world?","Indian Ocean","Atlantic Ocean","Pacific Ocean","Arctic Ocean",3],
  ["Who is known as the Father of Computers?","Charles Babbage","Alan Turing","Isaac Newton","Albert Einstein",1],
  ["Who wrote the National Anthem of India?","Rabindranath Tagore","Bankim Chandra Chatterjee","Kavi Pradeep","Sarojini Naidu",2],
  ["What is the chemical formula of water?","H2O2","CO2","H2O","O2",3],
  ["Which country won the Cricket World Cup 2023?","Australia","India","England","New Zealand",2],
  ["How many states are there in India?","28","29","30","27",1],
  ["Which is the fastest land animal?","Cheetah","Lion","Tiger","Leopard",1],
  ["Who is the CEO of Tesla?","Jeff Bezos","Elon Musk","Bill Gates","Mark Zuckerberg",2],
  ["Which gas do plants release during photosynthesis?","Oxygen","Carbon Dioxide","Nitrogen","Hydrogen",1],
  ["Which is the smallest prime number?","0","1","2","3",3],
  ["Which is the longest river in the world?","Nile","Amazon","Yangtze","Mississippi",1],
  ["Who painted the Mona Lisa?","Vincent van Gogh","Pablo Picasso","Leonardo da Vinci","Claude Monet",3]
]

prize =[100,200,300,400,500,600,700,800,900,1000,1100,1200,1300,1400,1500]

sum = 0
i = 0

for question in questions:
  print("\n" + question[0])
  print(f"a. {question[1]}")
  print(f"b. {question[2]}")
  print(f"c. {question[3]}")
  print(f"d. {question[4]}")

  a = int(input("Enter answer (1=A, 2=B, 3=C, 4=D): "))

  if a == question[5]:
    print("Correct answer!")
    sum += prize[i]
    i += 1
    print(f"Your total prize money is ₹{sum}")
    
  else:
    print(f"Incorrect! Correct answer is option {question[5]}.")
    print("Game Over! Better luck next time.")
    break
