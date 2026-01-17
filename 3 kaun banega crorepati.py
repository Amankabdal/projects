
#Excercise 3 (kaun banega crorepati)
import random
name=input("what's your name : ")
place=input("enter your address : ")

print("let's start the game")
print("Namaskar devio aur sajjano")
print("toh suru karte hai \n $$$$$$$$ KAUN BANEGA  CROREPATI $$$$$$$$")
print("Hamare saath  aaj hot seat par bathe hai ",place,"se",name)


easy_question=[
["What is the capital of Australia?", "Sydney", "Canberra", "Melbourne", "Brisbane", 2],
["Which gas is most abundant in Earth's atmosphere?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen", 3],
["Who wrote the Indian National Anthem?", "Bankim Chandra Chatterjee", "Subhas Chandra Bose", "Rabindranath Tagore", "Mahatma Gandhi", 3],
["Which article of the Indian Constitution deals with Fundamental Rights?", "Article 12-35", "Article 36-51", "Article 14", "Article 370", 1],
["What does CPU stand for?", "Central Process Unit", "Central Processing Unit", "Control Processing Unit", "Compute Power Unit", 2],
["Where is the headquarters of the United Nations?", "Geneva", "Paris", "New York", "London", 3],
["Who discovered gravity?", "Albert Einstein", "Isaac Newton", "Galileo Galilei", "Stephen Hawking", 2],
["Which river is known as the Ganga of the South?", "Cauvery", "Krishna", "Godavari", "Yamuna", 1],
["When did India gain independence?", "1945", "1947", "1950", "1948", 2],
["What is the capital of Rajasthan?", "Jaipur", "Jodhpur", "Udaipur", "Bikaner", 1],
["What does HTTP stand for?", "HyperText Transfer Protocol", "HighText Transfer Protocol", "HyperTool Transfer Protocol", "HyperText Transmission Protocol", 1],
["Who was the first President of India?", "Dr. Rajendra Prasad", "Dr. S. Radhakrishnan", "Zakir Hussain", "Jawaharlal Nehru", 1],
["Which is the longest river in the world?", "Amazon", "Yangtze", "Nile", "Mississippi", 3],
["How many continents are there?", "5", "6", "7", "8", 3],
["Who is known as the 'Father of the Indian Constitution'?", "Jawaharlal Nehru", "B. R. Ambedkar", "Sardar Patel", "Mahatma Gandhi", 2],
["Which part of the computer is considered the brain?", "RAM", "Hard Drive", "CPU", "Monitor", 3],
["Which city is known as the Silicon Valley of India?", "Hyderabad", "Pune", "Bangalore", "Chennai", 3],
["What is the national flower of India?", "Rose", "Lotus", "Marigold", "Sunflower", 2],
["Which country gifted the Statue of Liberty to the USA?", "England", "Germany", "France", "Canada", 3],
["Which Indian state has the longest coastline?", "Andhra Pradesh", "Tamil Nadu", "Maharashtra", "Gujarat", 4],
["What is the name of India's first satellite?", "INSAT-1", "Aryabhata", "Bhaskara", "Rohini", 2],
["Who was the first woman Prime Minister of India?", "Indira Gandhi", "Sarojini Naidu", "Pratibha Patil", "Sushma Swaraj", 1],
["Which planet is known as the Red Planet?", "Earth", "Jupiter", "Mars", "Venus", 3],
["Which is the largest desert in the world?", "Gobi", "Sahara", "Thar", "Kalahari", 2],
["Which Indian leader gave the slogan 'Jai Jawan Jai Kisan'?", "Jawaharlal Nehru", "Indira Gandhi", "Lal Bahadur Shastri", "Mahatma Gandhi", 3],
["What does RAM stand for?", "Read Access Memory", "Random Access Memory", "Run Access Memory", "Rapid Access Memory", 2],
["Which is the highest mountain peak in the world?", "Kanchenjunga", "K2", "Mount Everest", "Nanda Devi", 3],
["Who was the last Governor-General of India?", "C. Rajagopalachari", "Lord Mountbatten", "Lord Canning", "Warren Hastings", 1],
["Which river is called the lifeline of Egypt?", "Amazon", "Nile", "Tigris", "Euphrates", 2],
["Which is the smallest state in India by area?", "Goa", "Sikkim", "Tripura", "Manipur", 1],
["Which is the largest ocean in the world?", "Atlantic", "Indian", "Arctic", "Pacific", 4],
["What is the binary value of the decimal number 5?", "101", "110", "111", "100", 1],
["Which Mughal emperor built the Taj Mahal?", "Babur", "Akbar", "Shah Jahan", "Aurangzeb", 3],
["Which is the national bird of India?", "Sparrow", "Eagle", "Peacock", "Kingfisher", 3],
["What is the full form of HTML?", "HyperText Makeup Language", "HyperText Markup Language", "HighText Markup Language", "HyperText Making Language", 2],
["Who was the first man to walk on the moon?", "Yuri Gagarin", "Neil Armstrong", "Buzz Aldrin", "Michael Collins", 2],
["Which state in India shares its border with the maximum number of states?", "Uttar Pradesh", "Madhya Pradesh", "Bihar", "Rajasthan", 1],
["Which city is famous for the Charminar?", "Delhi", "Hyderabad", "Lucknow", "Agra", 2],
["Who invented the telephone?", "Thomas Edison", "Alexander Graham Bell", "James Watt", "Isaac Newton", 2],
["Where is the Indian Parliament located?", "Mumbai", "Kolkata", "Delhi", "Chennai", 3],
["Which Indian festival is known as the festival of colors?", "Diwali", "Eid", "Holi", "Baisakhi", 3],
["Who was the first Indian in space?", "Kalpana Chawla", "Rakesh Sharma", "Sunita Williams", "Vikram Sarabhai", 2],
["Which organ purifies blood in the human body?", "Lungs", "Heart", "Kidney", "Liver", 3],
["Which city is known as the financial capital of India?", "Delhi", "Bangalore", "Hyderabad", "Mumbai", 4],
["What is the currency of Japan?", "Won", "Yen", "Dollar", "Ringgit", 2],
["Which day is celebrated as Republic Day in India?", "15th August", "2nd October", "26th January", "14th November", 3],
["Who is known as the Iron Man of India?", "Subhas Chandra Bose", "B. R. Ambedkar", "Sardar Vallabhbhai Patel", "Lal Bahadur Shastri", 3],
["Which planet has the most moons?", "Mars", "Jupiter", "Saturn", "Neptune", 2],
["Which Indian state has the highest literacy rate?", "Kerala", "Goa", "Tamil Nadu", "Mizoram", 1]

]


medium_question= [
    ["Which city hosted the first modern Olympic Games in 1896?", "Athens", "Paris", "London", "Rome", 1],
    ["In which year was the United Nations founded?", "1942", "1945", "1948", "1950", 2],
    ["What is the largest planet in our Solar System?", "Earth", "Jupiter", "Saturn", "Neptune", 2],
    ["Which Indian state is famous for the Sun Temple at Konark?", "Odisha", "Gujarat", "Madhya Pradesh", "Bihar", 1],
    ["Who invented the World Wide Web?", "Tim Berners-Lee", "Bill Gates", "Steve Jobs", "Charles Babbage", 1],
    ["Which country is known as the Land of the Rising Sun?", "China", "Japan", "Thailand", "South Korea", 2],
    ["The famous ‘Mona Lisa’ painting was painted by?", "Pablo Picasso", "Leonardo da Vinci", "Vincent Van Gogh", "Michelangelo", 2],
    ["Which organ in the human body produces insulin?", "Liver", "Pancreas", "Kidney", "Stomach", 2],
    ["The Great Barrier Reef is located in which country?", "Indonesia", "Australia", "Philippines", "Fiji", 2],
    ["Which is the longest railway platform in the world?", "Gorakhpur", "Hubli", "Kharagpur", "Chennai Central", 1],
    ["Who was the first woman to win a Nobel Prize?", "Marie Curie", "Mother Teresa", "Florence Nightingale", "Rosalind Franklin", 1],
    ["Which planet is closest to the Sun?", "Mercury", "Venus", "Earth", "Mars", 1],
    ["Which element has the chemical symbol 'Au'?", "Silver", "Gold", "Copper", "Platinum", 2],
    ["Who wrote 'The Discovery of India'?", "Mahatma Gandhi", "Jawaharlal Nehru", "B.R. Ambedkar", "Sarojini Naidu", 2],
    ["Which is the largest gland in the human body?", "Pancreas", "Liver", "Kidney", "Thyroid", 2],
    ["In which state is the Gir National Park located?", "Madhya Pradesh", "Gujarat", "Rajasthan", "Maharashtra", 2],
    ["What is the capital of Canada?", "Toronto", "Vancouver", "Ottawa", "Montreal", 3],
    ["Which is the fastest land animal?", "Lion", "Cheetah", "Horse", "Tiger", 2],
    ["The currency of South Korea is called?", "Yuan", "Yen", "Won", "Baht", 3],
    ["Which Indian city is known as the ‘Manchester of India’?", "Mumbai", "Ahmedabad", "Surat", "Kanpur", 2],
    ["In which country was paper invented?", "India", "Egypt", "China", "Greece", 3],
    ["Who was the first recipient of the Bharat Ratna award?", "C. Rajagopalachari", "Sarvepalli Radhakrishnan", "C.V. Raman", "Jawaharlal Nehru", 1],
    ["Which vitamin is produced when our skin is exposed to sunlight?", "Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K", 3],
    ["Which Indian monument is called the 'Symbol of Love'?", "Red Fort", "Taj Mahal", "Qutub Minar", "India Gate", 2],
    ["In which city is the headquarters of ISRO located?", "Hyderabad", "Chennai", "Bengaluru", "Mumbai", 3],
    ["Which gas is used in fire extinguishers?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Helium", 2],
    ["The Battle of Plassey was fought in which year?", "1757", "1857", "1764", "1799", 1],
    ["What is the capital of Sri Lanka?", "Colombo", "Kandy", "Galle", "Jaffna", 1],
    ["Which river flows through London?", "Seine", "Thames", "Danube", "Rhine", 2],
    ["Which is the tallest building in the world as of 2025?", "Shanghai Tower", "Burj Khalifa", "Abraj Al-Bait", "Merdeka 118", 4],
    ["Who is known as the Missile Man of India?", "Vikram Sarabhai", "Dr. A.P.J. Abdul Kalam", "Satish Dhawan", "K. Sivan", 2],
    ["What is the smallest bone in the human body?", "Stapes", "Femur", "Ulna", "Clavicle", 1],
    ["Which Indian state has the largest area?", "Maharashtra", "Uttar Pradesh", "Rajasthan", "Madhya Pradesh", 3],
    ["What is the national sport of Japan?", "Sumo Wrestling", "Baseball", "Karate", "Judo", 1],
    ["Which is the most spoken language in the world?", "English", "Hindi", "Mandarin Chinese", "Spanish", 3],
    ["Who discovered penicillin?", "Marie Curie", "Alexander Fleming", "Louis Pasteur", "Robert Koch", 2],
    ["Which is the only continent with no active volcanoes?", "Asia", "Europe", "Australia", "Antarctica", 3],
    ["In which state is Kaziranga National Park located?", "West Bengal", "Assam", "Meghalaya", "Tripura", 2],
    ["What is the capital of Myanmar?", "Yangon", "Mandalay", "Naypyidaw", "Bagan", 3],
    ["Which Indian city is famous for its diamond industry?", "Surat", "Jaipur", "Mumbai", "Varanasi", 1],
    ["Which metal is liquid at room temperature?", "Gallium", "Mercury", "Sodium", "Cesium", 2],
    ["Which is the longest bone in the human body?", "Femur", "Tibia", "Fibula", "Humerus", 1],
    ["Which is the national animal of Australia?", "Kangaroo", "Emu", "Koala", "Platypus", 1],
    ["Who is the author of 'Harry Potter'?", "J.K. Rowling", "George R.R. Martin", "Suzanne Collins", "Stephen King", 1],
    ["Which Indian state is called the ‘Spice Garden of India’?", "Kerala", "Goa", "Tamil Nadu", "Assam", 1],
    ["The first Indian satellite launched in 1975 was named?", "Rohini", "INSAT-1", "Aryabhata", "Bhaskara", 3],
    ["Which Indian classical dance form originated in Andhra Pradesh?", "Bharatanatyam", "Kuchipudi", "Kathakali", "Odissi", 2],
    ["Which is the deepest ocean in the world?", "Atlantic", "Pacific", "Indian", "Arctic", 2],
    ["Which scientist proposed the three laws of motion?", "Einstein", "Newton", "Galileo", "Kepler", 2],
    ["Which is the largest plateau in the world?", "Deccan Plateau", "Tibetan Plateau", "Colorado Plateau", "Patagonian Plateau", 2]
]


hard_question=[
    ["Which Nobel Prize category was first awarded in 1969?", "Peace", "Literature", "Economics", "Medicine", 3],
    ["What is the smallest bone in the human body?", "Stapes", "Incus", "Malleus", "Cochlea", 1],
    ["In which year was the first manned mission to the moon?", "1967", "1968", "1969", "1970", 3],
    ["Who developed the theory of general relativity?", "Isaac Newton", "Albert Einstein", "Niels Bohr", "Max Planck", 2],
    ["Which Indian city is known as the ‘Manchester of the East’?", "Ahmedabad", "Kanpur", "Mumbai", "Surat", 1],
    ["The Battle of Plassey was fought in which year?", "1757", "1764", "1857", "1707", 1],
    ["Which is the longest mountain range in the world?", "Rockies", "Andes", "Himalayas", "Alps", 2],
    ["Who was the first Indian woman to go into space?", "Kalpana Chawla", "Sunita Williams", "Tessy Thomas", "Avani Chaturvedi", 1],
    ["Which is the largest gland in the human body?", "Pancreas", "Liver", "Thyroid", "Spleen", 2],
    ["Who painted the Mona Lisa?", "Vincent Van Gogh", "Leonardo da Vinci", "Michelangelo", "Raphael", 2],
    ["Which is the deepest ocean in the world?", "Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean", 3],
    ["In which year did India become a republic?", "1947", "1948", "1950", "1952", 3],
    ["Which country is the largest producer of coffee?", "Brazil", "Colombia", "Vietnam", "Ethiopia", 1],
    ["Who is known as the ‘Missile Man of India’?", "Vikram Sarabhai", "A. P. J. Abdul Kalam", "Satish Dhawan", "Homi Bhabha", 2],
    ["Which element has the chemical symbol 'Hg'?", "Mercury", "Magnesium", "Manganese", "Hydrogen", 1],
    ["Which planet has the most moons?", "Earth", "Jupiter", "Saturn", "Neptune", 3],
    ["What is the national flower of Japan?", "Lotus", "Cherry Blossom", "Rose", "Tulip", 2],
    ["Who invented the telephone?", "Alexander Graham Bell", "Thomas Edison", "Nikola Tesla", "Guglielmo Marconi", 1],
    ["Which is the longest river in India?", "Ganga", "Godavari", "Brahmaputra", "Yamuna", 1],
    ["What is the capital of Canada?", "Toronto", "Vancouver", "Ottawa", "Montreal", 3],
    ["In which year did World War II end?", "1943", "1944", "1945", "1946", 3],
    ["Which metal is liquid at room temperature?", "Mercury", "Sodium", "Lead", "Gallium", 1],
    ["What is the SI unit of force?", "Newton", "Pascal", "Joule", "Watt", 1],
    ["Which country hosted the 2016 Summer Olympics?", "China", "Brazil", "UK", "Russia", 2],
    ["What is the largest desert in the world?", "Gobi", "Kalahari", "Sahara", "Antarctic", 4],
    ["Which Indian leader was known as the ‘Iron Man of India’?", "Sardar Vallabhbhai Patel", "Jawaharlal Nehru", "Subhas Chandra Bose", "B. R. Ambedkar", 1],
    ["What is the currency of South Korea?", "Yuan", "Won", "Yen", "Ringgit", 2],
    ["Which gas is known as laughing gas?", "Nitrous Oxide", "Carbon Monoxide", "Sulphur Dioxide", "Oxygen", 1],
    ["In computing, what does 'HTTP' stand for?", "HyperText Transfer Protocol", "High Transfer Text Protocol", "Hyper Transfer Tool Protocol", "Hyper Transmission Text Protocol", 1],
    ["Which is the largest island in the world?", "Greenland", "Borneo", "Madagascar", "Sumatra", 1],
    ["Who is the author of ‘War and Peace’?", "Leo Tolstoy", "Fyodor Dostoevsky", "Anton Chekhov", "Maxim Gorky", 1],
    ["What is the capital of Norway?", "Bergen", "Oslo", "Trondheim", "Helsinki", 2],
    ["In which year was the first email sent?", "1971", "1981", "1991", "2001", 1],
    ["Which blood type is known as the universal donor?", "O+", "O-", "AB+", "AB-", 2],
    ["What is the study of fungi called?", "Botany", "Zoology", "Mycology", "Bacteriology", 3],
    ["Which city is known as the ‘Silicon Valley of India’?", "Pune", "Hyderabad", "Bangalore", "Chennai", 3],
    ["Which is the coldest place on Earth?", "Siberia", "Vostok Station", "Greenland", "Alaska", 2],
    ["Which is the largest ocean on Earth?", "Atlantic", "Pacific", "Indian", "Southern", 2],
    ["What is the national sport of Japan?", "Sumo Wrestling", "Karate", "Baseball", "Judo", 1],
    ["In which country did chess originate?", "India", "China", "Persia", "Russia", 1],
    ["What is the largest planet in our solar system?", "Earth", "Saturn", "Jupiter", "Neptune", 3],
    ["Which vitamin is produced when the skin is exposed to sunlight?", "Vitamin A", "Vitamin B12", "Vitamin C", "Vitamin D", 4],
    ["Who is the founder of Microsoft?", "Steve Jobs", "Bill Gates", "Larry Page", "Mark Zuckerberg", 2],
    ["What is the capital of Egypt?", "Cairo", "Alexandria", "Luxor", "Giza", 1],
    ["Which is the fastest land animal?", "Cheetah", "Pronghorn Antelope", "Horse", "Leopard", 1],
    ["Who discovered penicillin?", "Alexander Fleming", "Marie Curie", "Louis Pasteur", "Joseph Lister", 1],
    ["Which country is known as the Land of the Rising Sun?", "India", "Japan", "China", "Thailand", 2],
    ["In which year did the Titanic sink?", "1910", "1912", "1914", "1916", 2],
    ["Which Indian state has the longest coastline?", "Kerala", "Andhra Pradesh", "Gujarat", "Tamil Nadu", 3],
    ["What is the chemical symbol for gold?", "Ag", "Au", "Pt", "Pb", 2],
    ["Which is the largest animal on Earth?", "African Elephant", "Blue Whale", "Giraffe", "Colossal Squid", 2]
]


veryhard_question=[
["Which is the deepest known point on Earth’s seabed?", "Mariana Trench", "Tonga Trench", "Java Trench", "Puerto Rico Trench", 1],
["In which year was the first Nobel Prize awarded?", "1895", "1901", "1910", "1920", 2],
["Which planet has the longest day in our solar system?", "Venus", "Mercury", "Mars", "Saturn", 1],
["Who was the first woman to win a Nobel Prize?", "Marie Curie", "Bertha von Suttner", "Rosalind Franklin", "Dorothy Hodgkin", 1],
["Which Mughal Emperor built the Peacock Throne?", "Akbar", "Shah Jahan", "Aurangzeb", "Jahangir", 2],
["Which is the largest known living organism by area?", "Blue Whale", "Honey Fungus", "Giant Sequoia", "Great Barrier Reef", 2],
["In which country is the ancient city of Petra located?", "Jordan", "Egypt", "Syria", "Lebanon", 1],
["Which element has the highest melting point?", "Carbon", "Tungsten", "Osmium", "Rhenium", 2],
["Who wrote the play 'Waiting for Godot'?", "Samuel Beckett", "Arthur Miller", "Harold Pinter", "Eugene Ionesco", 1],
["Which is the smallest bone in the human body?", "Incus", "Malleus", "Stapes", "Fibula", 3],
["What is the SI unit of luminous intensity?", "Lux", "Candela", "Lumen", "Nit", 2],
["Which country was the first to grant women the right to vote?", "Finland", "New Zealand", "Norway", "Australia", 2],
["In computing, what does 'GPU' stand for?", "General Processing Unit", "Graphics Processing Unit", "Global Processing Unit", "Graphical Protocol Unit", 2],
["Who discovered penicillin?", "Alexander Fleming", "Louis Pasteur", "Joseph Lister", "Robert Koch", 1],
["In which year did the Berlin Wall fall?", "1987", "1988", "1989", "1990", 3],
["Which gas is used in atomic clocks?", "Cesium", "Radon", "Neon", "Argon", 1],
["Which is the longest bone in the human body?", "Femur", "Tibia", "Fibula", "Humerus", 1],
["In mathematics, who proved Fermat's Last Theorem?", "Andrew Wiles", "Pierre de Fermat", "Leonhard Euler", "Carl Gauss", 1],
["Which ancient civilization built Machu Picchu?", "Maya", "Aztec", "Inca", "Olmec", 3],
["Which Indian mathematician was known as the 'human computer'?", "C. R. Rao", "Shakuntala Devi", "Srinivasa Ramanujan", "Harish-Chandra", 2],
["The Chernobyl disaster occurred in which year?", "1984", "1985", "1986", "1987", 3],
["What is the chemical symbol for gold?", "Au", "Ag", "Pt", "Pb", 1],
["In which year was the World Wide Web first introduced to the public?", "1989", "1990", "1991", "1992", 3],
["Which was the first artificial satellite to be launched into space?", "Explorer 1", "Sputnik 1", "Vanguard 1", "Kosmos 1", 2],
["Which country is known as the Land of a Thousand Lakes?", "Norway", "Sweden", "Finland", "Canada", 3],
["Which is the heaviest naturally occurring element?", "Plutonium", "Uranium", "Osmium", "Lead", 2],
["Who painted 'The Persistence of Memory'?", "Pablo Picasso", "Salvador Dalí", "Claude Monet", "Vincent van Gogh", 2],
["What is the rarest naturally occurring element on Earth?", "Francium", "Astatine", "Promethium", "Rhenium", 2],
["Which was the first country to reach space with a manned mission?", "USA", "Russia", "China", "France", 2],
["In which year did India become a republic?", "1947", "1948", "1950", "1952", 3],
["What is the hardest naturally occurring mineral?", "Corundum", "Topaz", "Diamond", "Spinel", 3],
["Which is the oldest continuously inhabited city in the world?", "Damascus", "Jericho", "Varanasi", "Athens", 1],
["What is the study of coins called?", "Cartography", "Numismatics", "Philately", "Paleography", 2],
["Which Indian scientist won the Nobel Prize in Physics in 1930?", "C. V. Raman", "Homi Bhabha", "Satyendra Nath Bose", "Meghnad Saha", 1],
["Which African country was formerly known as Abyssinia?", "Sudan", "Ethiopia", "Somalia", "Eritrea", 2],
["What is the only metal that is liquid at room temperature?", "Mercury", "Gallium", "Cesium", "Bromine", 1],
["In which organ of the human body would you find the hippocampus?", "Brain", "Heart", "Liver", "Kidney", 1],
["What is the currency of South Korea?", "Yen", "Won", "Ringgit", "Baht", 2],
["Which scientist is known for the laws of planetary motion?", "Isaac Newton", "Galileo Galilei", "Johannes Kepler", "Tycho Brahe", 3],
["Who was the first person to win two Nobel Prizes?", "Linus Pauling", "Marie Curie", "John Bardeen", "Frederick Sanger", 2],
["What is the fastest land animal?", "Cheetah", "Pronghorn Antelope", "Springbok", "Ostrich", 1],
["Which Indian classical dance form originates from Assam?", "Kathak", "Sattriya", "Odissi", "Manipuri", 2],
["Who formulated the uncertainty principle?", "Albert Einstein", "Werner Heisenberg", "Niels Bohr", "Max Planck", 2],
["Which is the largest desert in the world?", "Gobi", "Antarctic", "Sahara", "Arctic", 2],
["What is the main ingredient in traditional Japanese miso soup?", "Soybeans", "Rice", "Barley", "Fish", 1],
["Which is the tallest waterfall in the world?", "Angel Falls", "Tugela Falls", "Niagara Falls", "Victoria Falls", 1],
["Which was the first country to adopt Christianity as its state religion?", "Armenia", "Italy", "Ethiopia", "Georgia", 1],
["What is the largest moon of Saturn?", "Europa", "Io", "Ganymede", "Titan", 4],
["Who was the first Emperor of China?", "Kublai Khan", "Qin Shi Huang", "Sun Yat-sen", "Wu Zetian", 2],
["What is the square root of 2025?", "44", "45", "46", "47", 2],
["Which is the largest internal organ in the human body?", "Liver", "Lungs", "Heart", "Kidneys", 1]
]


random.shuffle(easy_question)   # Shuffle easy questions before starting
random.shuffle(medium_question)   # Shuffle medium questions before starting
random.shuffle(hard_question)   # Shuffle hard questions before starting
random.shuffle(veryhard_question)   # Shuffle very hard questions before starting

levels=[1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000,70000000]
points=0
i=0
for i in range(0,16):
    if i<=4:
        ques=easy_question[i]
    elif i<=9:
        ques=medium_question[i-5]
    elif i<=12:
        ques=hard_question[i-10]
    else:
        ques=veryhard_question[i-14]

    print(f"\n\n $ {levels[i]} ke liye prasan aapke computer screen par hai ")
    print(f"question : {ques[0]}")
    print(f"a. {ques[1]}              b. {ques[2]}")
    print(f"c. {ques[3]}              d. {ques[4]}")
    reply=int(input("enter your answer(1-4)\nOR\nEnter '0' to exit : "))
    if (reply==0):
        print(f"You get $$ {levels[i-1]}")
        break
    if (reply==ques[-1]):
        print(f"correct answer you have won $ {levels[i]}")
        if(i==4):
            points=10000
            print(f" now you can take {points} home even if you give wrong ans")

        elif(i==9):
            points=360000
            print(f" now you can take {points} home even if you give wrong ans")

        elif(i==14):
            points=10000000
            print(f" now you can take {points} home even if you give wrong ans")

            
        elif(i==15):
            points=70000000
            print(f"CONGRATULATIONS you won THE GAME \n YOU ARE TAKING AWAY $${points} HOME")

    else:
        print("galat jawab")
        print("iss prasan kaa sahi javab hai",ques[-1])
        break

print(f"aapka hamare saath khelne ka shukriya")


