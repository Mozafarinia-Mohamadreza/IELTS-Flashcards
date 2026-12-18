"""
IELTS General Training picture vocabulary.

One card per line:   word | part of speech | meaning | Persian | example | picture search
Picture search (optional):  w:Title  = Wikipedia article,  c:words = Wikimedia Commons search,
                            -        = no picture,  empty = search for the word itself.
"""

RAW = r"""
## Home and furniture
sofa | n | a long soft seat for two or three people | مبل | We watched TV on the sofa. |
armchair | n | a comfortable chair with arms | صندلی راحتی | She read a book in the armchair. |
wardrobe | n | a tall cupboard for hanging clothes | کمد لباس | Hang your coat in the wardrobe. |
curtain | n | cloth that covers a window | پرده | Please close the curtains. |
carpet | n | thick fabric covering a floor | فرش، موکت | The carpet in the hall is new. |
shelf | n | a flat board fixed to a wall | قفسه | Put the books on the shelf. | c:wall shelf books
mirror | n | glass in which you can see yourself | آینه | There is a mirror in the bathroom. |
lamp | n | a device that gives light | چراغ | Switch on the lamp, please. | w:Electric_light
bookcase | n | furniture with shelves for books | کتابخانه (مبلمان) | The bookcase is full. | w:Bookcase
chest of drawers | n | a piece of furniture with drawers | دراور | Socks are in the top drawer. | w:Chest_of_drawers
fridge | n | a machine that keeps food cold | یخچال | Put the milk in the fridge. | w:Refrigerator
oven | n | a box for baking and roasting food | فر | Bake it in the oven for an hour. | w:Oven
microwave | n | an oven that heats food quickly | مایکروویو | Heat the soup in the microwave. | w:Microwave_oven
dishwasher | n | a machine for washing dishes | ماشین ظرفشویی | Load the dishwasher after dinner. | w:Dishwasher
washing machine | n | a machine for washing clothes | ماشین لباسشویی | The washing machine is broken. | w:Washing_machine
vacuum cleaner | n | a machine that sucks up dust | جارو برقی | I use a vacuum cleaner on the carpet. | w:Vacuum_cleaner
ironing board | n | a board for ironing clothes | میز اتو | Put the iron on the ironing board. | c:ironing board
balcony | n | a platform outside an upstairs window | بالکن | We have breakfast on the balcony. | w:Balcony
attic | n | a room just under the roof | زیرشیروانی | Old toys are stored in the attic. | w:Attic
basement | n | a room below ground level | زیرزمین | The basement is used for storage. | w:Basement
staircase | n | a set of stairs | راه‌پله | The staircase leads to the first floor. | w:Stairs
ceiling | n | the top inside surface of a room | سقف | The ceiling needs painting. | c:room ceiling
doorbell | n | a button or bell you ring at a door | زنگ در | Someone is ringing the doorbell. | w:Doorbell
key | n | a metal object that opens a lock | کلید | I lost my front-door key. | w:Key_(lock)
bathtub | n | a large container for taking a bath | وان حمام | She relaxed in the bathtub. | w:Bathtub
cushion | n | a soft pillow for a chair or sofa | کوسن | There are cushions on the sofa. | w:Cushion
blanket | n | a thick cover for a bed | پتو | Bring an extra blanket. | w:Blanket
mattress | n | the soft part of a bed you lie on | تشک | The mattress is very comfortable. | w:Mattress
radiator | n | a metal heater fixed to a wall | شوفاژ | Turn the radiator down. | w:Radiator_(heating)

## Renting and accommodation
landlord | n | a person who rents out a property | صاحب‌خانه | The landlord fixed the heating. | w:Landlord
tenant | n | a person who rents a home | مستأجر | The tenants pay rent monthly. | -
rent | n | money paid regularly to use a home | اجاره‌بها | The rent is due on the first. | -
deposit | n | money paid in advance as security | ودیعه، پیش‌پرداخت | You pay a month's rent as a deposit. | -
lease | n | a contract to rent a property | قرارداد اجاره | Sign the lease for one year. | -
apartment | n | a set of rooms in a larger building | آپارتمان | They live in a two-bedroom apartment. | w:Apartment
studio | n | a small flat with one main room | آپارتمان یک‌اتاقه | A studio is cheaper than a flat. | c:studio apartment interior
furnished | adj | with furniture already included | مبله | I'm looking for a furnished flat. | c:furnished living room
utilities | n | services such as gas, water and electricity | خدمات شهری (آب، برق، گاز) | Utilities are included in the rent. | c:utility meters
bill | n | a written request for payment | قبض | The electricity bill came today. | c:electricity bill
neighbour | n | a person living next door | همسایه | Our neighbour is very friendly. | -
notice board | n | a board for posting information | تابلو اعلانات | Check the notice board for news. | c:notice board
leak | n | a hole through which liquid escapes | نشتی | There is a leak in the roof. | c:leaking pipe
air conditioning | n | a system for cooling air indoors | تهویه مطبوع | The room has air conditioning. | w:Air_conditioning
parking space | n | a place to leave a car | جای پارک | Each flat has a parking space. | c:parking space
garage | n | a building for keeping a car | گاراژ | The car is in the garage. | w:Garage_(residential)
garden | n | land with plants beside a house | باغچه، باغ | We have a small garden. | w:Garden
hostel | n | cheap accommodation for travellers | مهمان‌خانه ارزان | We stayed in a youth hostel. | w:Hostel
dormitory | n | a large room or building where students sleep | خوابگاه | She lives in a university dormitory. | w:Dormitory
lift | n | a machine that carries people between floors | آسانسور | Take the lift to the fifth floor. | w:Elevator
entrance | n | a way into a building | ورودی | The entrance is on the left. | c:building entrance door
reception | n | the desk where visitors are welcomed | پذیرش | Leave your key at reception. | c:hotel reception desk
furniture | n | tables, chairs, beds and similar objects | مبلمان | We need some new furniture. | w:Furniture
repair | v | to fix something broken | تعمیر کردن | The landlord will repair the heater. | -

## Travel and transport
passport | n | an official document for travelling abroad | گذرنامه | Don't forget your passport. | w:Passport
visa | n | permission to enter a country | روادید | You need a visa for a long stay. | w:Travel_visa
luggage | n | bags and cases you take on a journey | بار، چمدان‌ها | Collect your luggage at the carousel. | c:airport luggage
suitcase | n | a large case for carrying clothes | چمدان | My suitcase is too heavy. | w:Suitcase
backpack | n | a bag carried on your back | کوله‌پشتی | He travelled with only a backpack. | w:Backpack
boarding pass | n | a ticket you show to get on a plane | کارت پرواز | Show your boarding pass at the gate. | w:Boarding_pass
ticket | n | a paper or card that lets you travel | بلیت | I bought a return ticket. | c:train ticket
timetable | n | a list of times of buses or trains | جدول زمانی | Check the train timetable. | c:railway timetable
platform | n | the raised area where passengers wait for trains | سکو | The train leaves from platform 4. | c:railway platform
departure | n | the act of leaving | حرکت، پرواز (خروج) | The departure time is 9 a.m. | c:airport departures board
arrival | n | the act of reaching a place | ورود، رسیدن | Arrivals are on the ground floor. | c:airport arrivals hall
delay | n | a period of waiting longer than expected | تأخیر | There was a two-hour delay. | -
runway | n | a long strip where planes take off and land | باند فرودگاه | The plane waited on the runway. | w:Runway
airport | n | a place where planes take off and land | فرودگاه | The airport is far from the city. | w:Airport
terminal | n | a large building at an airport | ترمینال | Terminal 2 is for international flights. | c:airport terminal
check-in | n | the place where you register for a flight | پذیرش پرواز | Check-in opens three hours before. | c:airport check-in desk
customs | n | the place where bags are checked at a border | گمرک | We went through customs quickly. | c:customs control airport
taxi | n | a car with a driver you pay to take you somewhere | تاکسی | Let's take a taxi to the hotel. | w:Taxicab
bus stop | n | a place where buses stop for passengers | ایستگاه اتوبوس | Wait at the bus stop. | c:bus stop
subway | n | an underground railway | مترو | The subway is fast and cheap. | c:subway station
tram | n | an electric vehicle that runs on rails in streets | تراموا | I go to work by tram. | w:Tram
ferry | n | a boat that carries passengers and cars | کشتی مسافربری | The ferry crosses the river. | w:Ferry
bicycle | n | a vehicle with two wheels that you pedal | دوچرخه | She rides a bicycle to school. | w:Bicycle
helmet | n | a hard hat that protects your head | کلاه ایمنی | Always wear a helmet when cycling. | c:bicycle helmet
petrol station | n | a place where you buy fuel for a car | پمپ بنزین | Stop at the petrol station. | w:Filling_station
roundabout | n | a circular junction where traffic goes round | میدان (دوار) | Take the second exit at the roundabout. | c:roundabout road
traffic lights | n | red, amber and green lights controlling traffic | چراغ راهنمایی | Stop at the traffic lights. | w:Traffic_light
zebra crossing | n | black and white stripes where pedestrians cross | خط عابر پیاده | Cross at the zebra crossing. | w:Pedestrian_crossing
motorway | n | a wide road for fast long-distance traffic | بزرگراه | The motorway was busy. | c:motorway
map | n | a drawing of an area showing roads and places | نقشه | I need a map of the city. | w:Map
driving licence | n | an official document allowing you to drive | گواهینامه رانندگی | Bring your driving licence. | w:Driver's_license
return ticket | n | a ticket for a journey there and back | بلیت رفت و برگشت | A return ticket is cheaper. | c:return train ticket

## Holidays and places
beach | n | an area of sand beside the sea | ساحل | We spent the day on the beach. | w:Beach
mountain | n | a very high hill | کوه | They climbed the mountain. | w:Mountain
lake | n | a large area of water surrounded by land | دریاچه | We swam in the lake. | w:Lake
island | n | land surrounded by water | جزیره | The island is small and quiet. | w:Island
forest | n | a large area covered with trees | جنگل | We walked through the forest. | w:Forest
waterfall | n | water falling from a height | آبشار | The waterfall is spectacular. | w:Waterfall
desert | n | a very dry area with little rain | بیابان، صحرا | Camels live in the desert. | w:Desert
hotel | n | a building where you pay to stay | هتل | We booked a hotel near the beach. | c:hotel building
campsite | n | a place where you can put up a tent | محل کمپینگ | The campsite has showers. | c:campsite tents
tent | n | a shelter made of cloth | چادر (چادر مسافرتی) | We put up the tent. | w:Tent
sightseeing | n | visiting famous places as a tourist | بازدید از جاهای دیدنی | We went sightseeing in Rome. | c:tourists sightseeing
souvenir | n | an object you buy to remember a place | سوغاتی | I bought a souvenir for my mum. | c:souvenir shop
museum | n | a building where objects of interest are shown | موزه | The museum is open daily. | c:museum interior
castle | n | a large old building with thick walls | قلعه | We visited a medieval castle. | w:Castle
tour guide | n | a person who shows tourists around | راهنمای تور | The tour guide spoke three languages. | c:tour guide group
brochure | n | a small booklet with information | بروشور | Take a brochure from the desk. | w:Brochure
resort | n | a place popular for holidays | تفریحگاه | It's a ski resort. | c:holiday resort
cruise | n | a holiday on a large ship | سفر دریایی تفریحی | They went on a Caribbean cruise. | w:Cruise_ship
harbour | n | a sheltered area of water for ships | بندر | Boats are tied up in the harbour. | w:Harbor
cliff | n | a steep rock face by the sea | صخره، پرتگاه | We walked along the cliff. | w:Cliff
valley | n | low land between hills | دره | A river runs through the valley. | w:Valley
bridge | n | a structure that carries a road over water | پل | We crossed the old bridge. | w:Bridge
statue | n | a figure made of stone or metal | مجسمه | There is a statue in the square. | w:Statue
postcard | n | a card sent without an envelope | کارت‌پستال | I sent you a postcard. | w:Postcard
sunscreen | n | cream that protects skin from the sun | ضدآفتاب | Put on some sunscreen. | w:Sunscreen
swimming pool | n | a pool for swimming | استخر | The hotel has a swimming pool. | w:Swimming_pool

## Shopping and money
receipt | n | a paper proving you have paid | رسید | Keep the receipt in case of problems. | w:Receipt
refund | n | money returned when you give back a purchase | بازپرداخت | I asked for a refund. | -
discount | n | a reduction in price | تخفیف | Students get a discount. | -
sale | n | a time when goods are sold at lower prices | حراج | The shoes are on sale. | c:shop sale sign
shopping trolley | n | a cart used in a supermarket | چرخ خرید | Take a trolley from the entrance. | c:shopping trolley
basket | n | a container with a handle for carrying goods | سبد | Put the eggs in the basket. | w:Basket
cashier | n | a person who takes payments in a shop | صندوقدار | Pay the cashier at the till. | c:cashier supermarket
checkout | n | the place where you pay in a shop | صندوق پرداخت | There was a long queue at the checkout. | c:supermarket checkout
supermarket | n | a large shop selling food and household goods | سوپرمارکت | I shop at the supermarket weekly. | w:Supermarket
market stall | n | a small table or booth selling goods | غرفه‌ی بازار | He sells fruit at a market stall. | c:market stall fruit
price tag | n | a label showing the cost | برچسب قیمت | The price tag says ten pounds. | w:Price_tag
credit card | n | a card used to buy now and pay later | کارت اعتباری | Can I pay by credit card? | w:Credit_card
cash | n | money in notes and coins | پول نقد | I only have cash. | c:cash banknotes
coin | n | a small round piece of metal money | سکه | Put a coin in the machine. | w:Coin
banknote | n | a piece of paper money | اسکناس | He handed over a banknote. | w:Banknote
wallet | n | a small flat case for money and cards | کیف پول | My wallet was stolen. | w:Wallet
purse | n | a small bag for coins | کیف پول (خانم‌ها) | She took a coin from her purse. | c:purse coin
cash machine | n | a machine that gives out money | دستگاه خودپرداز | Use the cash machine outside. | w:Automated_teller_machine
change | n | money returned after paying; coins | پول خرد؛ باقی‌مانده | Keep the change. | -
warranty | n | a promise to repair a product if it breaks | گارانتی | The laptop has a two-year warranty. | -
brand | n | a name that identifies a product | برند | This brand is very popular. | -
queue | n | a line of people waiting | صف | We stood in a queue. | c:people waiting in queue
aisle | n | a passage between shelves | راهرو (بین قفسه‌ها) | Fruit is in aisle three. | c:supermarket aisle
parcel | n | something wrapped for posting | بسته‌ی پستی | A parcel arrived this morning. | w:Parcel_(package)
voucher | n | a paper that can be exchanged for goods | کوپن | I have a gift voucher. | c:gift voucher
delivery | n | the carrying of goods to a place | تحویل، ارسال | Delivery takes three days. | c:delivery van
bargain | n | something bought cheaply | معامله‌ی ارزان | At that price it's a bargain. | -
bakery | n | a shop that sells bread and cakes | نانوایی | Buy rolls at the bakery. | c:bakery shop
butcher | n | a person or shop selling meat | قصاب | The butcher cut the meat. | c:butcher shop

## Food and cooking
ingredient | n | one of the foods used to make a dish | ماده‌ی اولیه | Flour is the main ingredient. | c:cooking ingredients
recipe | n | instructions for cooking a dish | دستور پخت | Follow the recipe carefully. | w:Recipe
vegetable | n | a plant used as food, such as a carrot | سبزی | Eat more vegetables. | c:vegetables market
fruit | n | sweet food from plants, such as an apple | میوه | I eat fruit every day. | w:Fruit
bread | n | a baked food made from flour | نان | Fresh bread smells wonderful. | w:Bread
cheese | n | a food made from milk | پنیر | I like cheese on toast. | w:Cheese
butter | n | a soft yellow fat made from milk | کره | Spread butter on the bread. | w:Butter
flour | n | powder made from grain | آرد | You need two cups of flour. | w:Flour
sugar | n | a sweet substance used in food and drinks | شکر | Do you take sugar in tea? | w:Sugar
salt | n | a white substance that flavours food | نمک | Add a pinch of salt. | w:Salt
rice | n | small white grains cooked as food | برنج | Rice is a staple food. | w:Rice
pasta | n | Italian food made from flour and water | پاستا | We had pasta for dinner. | w:Pasta
soup | n | a liquid food made by boiling ingredients | سوپ | Hot soup is perfect in winter. | w:Soup
salad | n | a mixture of cold raw vegetables | سالاد | I'll have a green salad. | w:Salad
sandwich | n | two slices of bread with a filling | ساندویچ | I made a cheese sandwich. | w:Sandwich
steak | n | a thick slice of meat | استیک | I'd like my steak well done. | w:Steak
dessert | n | a sweet dish at the end of a meal | دسر | What's for dessert? | w:Dessert
snack | n | a small amount of food between meals | تنقلات | Have a snack before the exam. | c:snacks
beverage | n | a drink | نوشیدنی | Beverages are free. | c:soft drinks beverages
frying pan | n | a flat pan for frying | ماهیتابه | Heat oil in a frying pan. | w:Frying_pan
saucepan | n | a deep cooking pot with a handle | قابلمه‌ی دسته‌دار | Boil water in a saucepan. | w:Saucepan
knife | n | a tool with a sharp blade | چاقو | Cut the bread with a knife. | w:Knife
spoon | n | a tool for eating liquid food | قاشق | Stir with a spoon. | w:Spoon
fork | n | a tool with points for eating | چنگال | Use a fork for the pasta. | w:Fork
plate | n | a flat dish for food | بشقاب | Clear the plates, please. | c:dinner plate
bowl | n | a deep round dish | کاسه | A bowl of soup, please. | c:bowl
kettle | n | a container for boiling water | کتری | Put the kettle on. | w:Kettle
chopping board | n | a board for cutting food on | تخته‌ی برش | Use a chopping board. | c:chopping board
boil | v | to heat a liquid until it bubbles | جوشاندن | Boil the potatoes for ten minutes. | c:boiling water pot
fry | v | to cook in hot oil | سرخ کردن | Fry the onions gently. | c:frying onions
bake | v | to cook in an oven | پختن (در فر) | I bake bread on Sundays. | c:baking bread oven
grill | v | to cook under direct heat | کباب کردن | Grill the fish for five minutes. | c:grilling fish
peel | v | to remove the skin of fruit or vegetables | پوست کندن | Peel the apples. | c:peeling apple
slice | v | to cut into thin pieces | برش دادن | Slice the tomatoes. | c:slicing tomatoes

## Health and the body
headache | n | a pain in the head | سردرد | I have a terrible headache. | -
fever | n | a high body temperature | تب | She has a high fever. | w:Fever
cough | n | a sudden noisy release of air from the throat | سرفه | He has a bad cough. | -
cold | n | a common illness with a runny nose | سرماخوردگی | I caught a cold. | -
injury | n | physical harm to the body | آسیب، جراحت | He missed the match because of an injury. | -
bandage | n | a strip of cloth to protect a wound | باندیج | The nurse put a bandage on his arm. | w:Bandage
plaster | n | a small sticky cover for a cut | چسب زخم | Put a plaster on it. | w:Adhesive_bandage
prescription | n | a doctor's written order for medicine | نسخه | You need a prescription for this. | w:Medical_prescription
pharmacy | n | a shop where medicines are sold | داروخانه | Pick it up at the pharmacy. | w:Pharmacy
ambulance | n | a vehicle that takes sick people to hospital | آمبولانس | Call an ambulance! | w:Ambulance
hospital | n | a place where sick people are treated | بیمارستان | He was taken to hospital. | w:Hospital
surgeon | n | a doctor who performs operations | جراح | The surgeon operated for three hours. | c:surgeon operating
nurse | n | a person who cares for patients | پرستار | The nurse took my temperature. | w:Nursing
dentist | n | a person who treats teeth | دندانپزشک | I have an appointment at the dentist. | w:Dentist
appointment | n | an arrangement to see someone at a fixed time | وقت قبلی | I made an appointment with the doctor. | -
symptom | n | a sign of illness | علامت بیماری | A rash is a symptom of measles. | -
allergy | n | a bad reaction to a substance | آلرژی | She has a nut allergy. | w:Allergy
medicine | n | a substance taken to treat illness | دارو | Take this medicine twice a day. | c:medicine bottle pills
tablet | n | a small solid piece of medicine | قرص | Take one tablet after meals. | w:Tablet_(pharmacy)
thermometer | n | an instrument for measuring temperature | دماسنج | Put the thermometer under your tongue. | w:Thermometer
stethoscope | n | an instrument doctors use to listen to the heart | گوشی پزشکی | The doctor used a stethoscope. | w:Stethoscope
wheelchair | n | a chair with wheels for people who cannot walk | ویلچر | The building is wheelchair accessible. | w:Wheelchair
crutches | n | sticks that help you walk with an injured leg | عصای زیر بغل | He walked on crutches. | w:Crutch
blood pressure | n | the force of blood in the arteries | فشار خون | The nurse checked my blood pressure. | c:blood pressure measurement
vaccination | n | an injection that protects against disease | واکسیناسیون | Children get vaccinations. | w:Vaccination
bruise | n | a dark mark on the skin after a knock | کبودی | I have a bruise on my knee. | w:Bruise
sprain | n | an injury to a joint caused by twisting | رگ به رگ شدن | He has a sprained ankle. | c:sprained ankle
stomach ache | n | pain in the stomach | دل‌درد | I've got a stomach ache. | -
sore throat | n | pain in the throat | گلودرد | A sore throat can mean a cold. | -
gym | n | a place with equipment for exercise | باشگاه بدنسازی | I go to the gym three times a week. | w:Gym

## Work and office
employer | n | a person or company that employs people | کارفرما | My employer offers training. | -
employee | n | a person paid to work for someone | کارمند | The company has 200 employees. | -
colleague | n | a person you work with | همکار | I'm having lunch with a colleague. | -
manager | n | a person who is in charge of a team | مدیر | Speak to the manager. | w:Manager
salary | n | fixed pay received monthly | حقوق ماهانه | He earns a good salary. | -
wage | n | pay received for work, often hourly | دستمزد | The minimum wage has risen. | -
shift | n | a period of work at fixed hours | شیفت کاری | She works the night shift. | -
overtime | n | extra hours worked | اضافه‌کاری | We were paid for overtime. | -
vacancy | n | a job that is available | موقعیت شغلی خالی | There is a vacancy in sales. | -
application form | n | a form used to apply for a job | فرم درخواست | Fill in the application form. | c:application form
CV | n | a document listing your education and work | رزومه | Send your CV by email. | w:Curriculum_vitae
interview | n | a formal meeting to assess a job candidate | مصاحبه | I have an interview tomorrow. | c:job interview
qualification | n | an exam passed or course completed | مدرک | You need a teaching qualification. | -
experience | n | knowledge gained from doing something | تجربه | She has five years' experience. | -
contract | n | a legal agreement about work | قرارداد | He signed a one-year contract. | w:Contract
promotion | n | a move to a more senior job | ترفیع | She got a promotion. | -
resign | v | to officially leave your job | استعفا دادن | He resigned last month. | -
retire | v | to stop working because of age | بازنشسته شدن | My father retires next year. | -
meeting | n | an event where people discuss something | جلسه | The meeting starts at ten. | c:business meeting
deadline | n | the time by which something must be finished | مهلت | The deadline is Friday. | -
photocopier | n | a machine that copies documents | دستگاه فتوکپی | The photocopier is out of paper. | w:Photocopier
printer | n | a machine that prints documents | چاپگر | The printer is jammed. | w:Computer_printer
stapler | n | a tool that fastens papers with staples | منگنه | Pass me the stapler. | w:Stapler
desk | n | a table for working at | میز کار | His desk is always tidy. | c:office desk
filing cabinet | n | a cabinet for keeping documents | کمد بایگانی | Put the files in the filing cabinet. | w:Filing_cabinet
uniform | n | special clothes worn by a group | یونیفرم | The staff wear a uniform. | c:work uniform
apprentice | n | a person learning a trade | شاگرد، کارآموز | He is an apprentice electrician. | w:Apprenticeship
trainee | n | a person who is being trained | کارآموز | The trainee shadowed a manager. | -
reception desk | n | the desk where visitors check in | میز پذیرش | Wait at the reception desk. | c:reception desk office
workshop | n | a room for making things; a training session | کارگاه | There's a workshop on Friday. | w:Workshop
safety helmet | n | a hard hat worn at work | کلاه ایمنی کار | Wear a safety helmet on site. | w:Hard_hat
cafeteria | n | a restaurant where you serve yourself | کافه‌تریا | We eat in the staff cafeteria. | c:staff cafeteria canteen

## Education and courses
lecture | n | a talk given to students | سخنرانی (کلاس) | The lecture lasts an hour. | c:university lecture
tutor | n | a teacher who works with one student or a small group | معلم خصوصی | My tutor helped me with the essay. | -
assignment | n | a task given to a student | تکلیف | Hand in your assignment on Monday. | -
campus | n | the grounds of a university | پردیس دانشگاه | The campus has a library. | w:Campus
library | n | a place where books can be borrowed | کتابخانه | I borrowed books from the library. | c:library interior
laboratory | n | a room for scientific experiments | آزمایشگاه | Students work in the laboratory. | w:Laboratory
classroom | n | a room where lessons take place | کلاس درس | The classroom is on the second floor. | c:classroom
whiteboard | n | a board you write on with markers | تخته‌ی وایت‌برد | Write it on the whiteboard. | w:Whiteboard
notebook | n | a book of blank pages for notes | دفترچه | Take notes in your notebook. | w:Notebook
textbook | n | a book used for studying a subject | کتاب درسی | Open your textbook at page 20. | w:Textbook
dictionary | n | a book that explains words | فرهنگ لغت | Look it up in a dictionary. | w:Dictionary
calculator | n | a device for doing sums | ماشین‌حساب | Use a calculator for this. | w:Calculator
enrol | v | to register for a course | ثبت‌نام کردن | I enrolled on an evening class. | -
graduate | v | to finish a university degree | فارغ‌التحصیل شدن | She graduated in 2020. | w:Graduation
degree | n | a qualification from a university | مدرک دانشگاهی | He has a degree in engineering. | -
certificate | n | an official document proving you passed | گواهینامه | You will receive a certificate. | w:Academic_certificate
scholarship | n | money given to a student to pay for study | بورسیه | She won a scholarship. | -
semester | n | half of an academic year | نیم‌سال تحصیلی | The semester starts in September. | -
exam | n | a formal test | امتحان | I have an exam tomorrow. | c:students exam
tuition | n | teaching; the fee for it | شهریه؛ آموزش | Tuition fees are rising. | -
seminar | n | a small class for discussion | سمینار | The seminar is in room 12. | c:seminar room
club | n | a group of people with a shared interest | باشگاه، انجمن | I joined the chess club. | -
timetable | n | a list of lessons and times | برنامه‌ی کلاسی | Check the class timetable. | c:school timetable
canteen | n | a place in a school where meals are served | سلف (غذاخوری) | We eat in the canteen. | c:school canteen
backpack | n | a bag carried on the back | کوله‌پشتی | Pack your backpack. | w:Backpack

## Weather and seasons
sunshine | n | light and warmth from the sun | آفتاب | We enjoyed the sunshine. | w:Sunlight
cloud | n | a white or grey mass in the sky | ابر | There isn't a cloud in the sky. | w:Cloud
rain | n | water falling from clouds | باران | The rain stopped at noon. | c:rain on street
drizzle | n | very light rain | نم‌نم باران | It was just a light drizzle. | c:drizzle rain
thunderstorm | n | a storm with thunder and lightning | طوفان همراه با رعد و برق | A thunderstorm is coming. | w:Thunderstorm
lightning | n | a flash of light in the sky during a storm | آذرخش | Lightning struck the tree. | w:Lightning
fog | n | thick cloud near the ground | مه | Fog delayed the flights. | w:Fog
breeze | n | a gentle wind | نسیم | A cool breeze came off the sea. | -
rainbow | n | an arc of colours in the sky | رنگین‌کمان | We saw a rainbow after the rain. | w:Rainbow
snow | n | frozen water falling as white flakes | برف | Children played in the snow. | w:Snow
frost | n | a thin white layer of ice on surfaces | یخ‌زدگی، شبنم یخ‌زده | There was frost this morning. | w:Frost
heatwave | n | a period of very hot weather | موج گرما | The heatwave lasted a week. | w:Heat_wave
drought | n | a long period without rain | خشکسالی | The drought ruined the harvest. | w:Drought
flood | n | a large amount of water covering dry land | سیل | The flood damaged many homes. | w:Flood
umbrella | n | a folding cover that protects from rain | چتر | Take an umbrella; it may rain. | w:Umbrella
raincoat | n | a waterproof coat | بارانی | He wore a raincoat. | w:Raincoat
forecast | n | a prediction of future weather | پیش‌بینی هوا | The forecast says sunny. | c:weather forecast map
temperature | n | how hot or cold something is | دما | The temperature is 25 degrees. | -
puddle | n | a small pool of rainwater | چاله‌ی آب | Don't step in the puddle. | w:Puddle
hail | n | small balls of ice falling from clouds | تگرگ | Hail damaged the car. | w:Hail
season | n | one of the four parts of the year | فصل | Spring is my favourite season. | -
autumn | n | the season between summer and winter | پاییز | Leaves fall in autumn. | w:Autumn

## Animals and nature
sheep | n | a farm animal kept for wool | گوسفند | Sheep graze on the hills. | w:Sheep
cow | n | a large farm animal that gives milk | گاو | The cow was in the field. | w:Cattle
horse | n | a large animal people ride | اسب | She learned to ride a horse. | w:Horse
goat | n | a farm animal with horns | بز | Goats climb well. | w:Goat
rabbit | n | a small furry animal with long ears | خرگوش | The rabbit hopped away. | w:Rabbit
fox | n | a wild animal with a bushy tail | روباه | A fox crossed the road. | w:Fox
wolf | n | a wild animal like a large dog | گرگ | Wolves hunt in packs. | w:Wolf
bear | n | a large heavy wild animal | خرس | We saw a bear in the forest. | w:Bear
deer | n | a graceful animal with antlers | آهو، گوزن | A deer stood by the road. | w:Deer
eagle | n | a large bird of prey | عقاب | An eagle flew overhead. | w:Eagle
owl | n | a night bird with large eyes | جغد | The owl hooted at night. | w:Owl
parrot | n | a colourful bird that can copy speech | طوطی | The parrot says hello. | w:Parrot
dolphin | n | an intelligent sea mammal | دلفین | Dolphins swam beside the boat. | w:Dolphin
shark | n | a large fish with sharp teeth | کوسه | Sharks live in warm seas. | w:Shark
turtle | n | a reptile with a hard shell | لاک‌پشت | The turtle moved slowly. | w:Turtle
snake | n | a long thin reptile without legs | مار | Be careful of snakes. | w:Snake
frog | n | a small jumping animal living near water | قورباغه | A frog jumped into the pond. | w:Frog
ant | n | a tiny insect that lives in groups | مورچه | Ants carried food away. | w:Ant
bee | n | a flying insect that makes honey | زنبور عسل | A bee landed on the flower. | w:Bee
butterfly | n | an insect with large colourful wings | پروانه | A butterfly landed on my hand. | w:Butterfly
tree | n | a tall plant with a trunk and branches | درخت | We sat under a tree. | w:Tree
flower | n | the colourful part of a plant | گل | She picked a flower. | w:Flower
grass | n | a green plant covering the ground | چمن | Don't walk on the grass. | w:Grass
leaf | n | a flat green part of a plant | برگ | A leaf fell on the path. | w:Leaf
rock | n | a large piece of stone | صخره، سنگ | He sat on a large rock. | w:Rock_(geology)
river | n | a large natural stream of water | رودخانه | The river flows to the sea. | w:River
pond | n | a small area of still water | برکه | Ducks swam on the pond. | w:Pond
farm | n | land used for growing crops or keeping animals | مزرعه | They live on a farm. | w:Farm

## Clothes and appearance
jacket | n | a short coat | ژاکت، کت کوتاه | Put on your jacket. | w:Jacket
coat | n | a long outer garment | پالتو | It's cold, so wear a coat. | w:Coat_(clothing)
scarf | n | a long piece of cloth worn round the neck | شال گردن | She wore a woollen scarf. | w:Scarf
gloves | n | coverings for the hands | دستکش | Take your gloves. | w:Glove
hat | n | a covering for the head | کلاه | He wore a straw hat. | w:Hat
boots | n | strong shoes covering the ankle | چکمه | Wear boots in the snow. | w:Boot
sandals | n | open shoes worn in warm weather | صندل | I wear sandals in summer. | w:Sandal
trainers | n | shoes for sports | کفش ورزشی | I bought new trainers. | w:Sneakers
jeans | n | trousers made of denim | شلوار جین | He wore blue jeans. | w:Jeans
shirt | n | a garment with a collar and buttons | پیراهن | He ironed his shirt. | w:Shirt
sweater | n | a warm knitted top | پلیور | I knitted a sweater. | w:Sweater
skirt | n | a garment that hangs from the waist | دامن | She wore a long skirt. | w:Skirt
dress | n | a one-piece garment for women | لباس زنانه | A red dress hung in the shop. | w:Dress
suit | n | a matching jacket and trousers | کت و شلوار | He wore a dark suit. | w:Suit
tie | n | a narrow band worn round the neck | کراوات | Straighten your tie. | w:Necktie
belt | n | a band worn round the waist | کمربند | Fasten your belt. | w:Belt_(clothing)
socks | n | coverings for the feet | جوراب | These socks are warm. | w:Sock
pyjamas | n | clothes worn in bed | پیژامه | She put on her pyjamas. | w:Pajamas
swimsuit | n | clothing worn for swimming | لباس شنا | Pack your swimsuit. | w:Swimsuit
sunglasses | n | dark glasses that protect eyes from the sun | عینک آفتابی | Wear sunglasses. | w:Sunglasses
necklace | n | jewellery worn around the neck | گردنبند | She wore a gold necklace. | w:Necklace
ring | n | a circle of jewellery worn on a finger | انگشتر | He lost his ring. | w:Ring_(jewellery)
handbag | n | a small bag carried by hand | کیف دستی | She opened her handbag. | w:Handbag
tracksuit | n | a loose suit for sport | لباس گرمکن | He trains in a tracksuit. | w:Tracksuit

## Hobbies, sports and leisure
jogging | n | running slowly for exercise | دویدن آهسته | I go jogging every morning. | c:jogging
swimming | n | moving through water using your arms and legs | شنا | Swimming is good exercise. | w:Swimming_(sport)
cycling | n | riding a bicycle | دوچرخه‌سواری | We went cycling on Sunday. | w:Cycling
hiking | n | walking long distances in nature | کوهپیمایی | Hiking is my hobby. | w:Hiking
fishing | n | trying to catch fish | ماهیگیری | He goes fishing at weekends. | w:Fishing
camping | n | staying outdoors in a tent | کمپینگ | We went camping by the lake. | w:Camping
gardening | n | growing plants as a hobby | باغبانی | Gardening relaxes me. | w:Gardening
painting | n | making pictures with paint | نقاشی | She enjoys painting. | w:Painting
knitting | n | making clothes with wool and needles | بافتنی | My grandma loves knitting. | w:Knitting
photography | n | taking photographs | عکاسی | His hobby is photography. | w:Photography
chess | n | a board game for two players | شطرنج | Do you play chess? | w:Chess
board game | n | a game played on a board | بازی رومیزی | We played a board game. | c:board game family
stadium | n | a large building for sports events | استادیوم | The stadium holds 50,000 people. | w:Stadium
referee | n | an official who controls a match | داور | The referee blew the whistle. | w:Referee
trophy | n | a cup given to a winner | جام | They won the trophy. | w:Trophy
tournament | n | a series of games to find a winner | مسابقات حذفی | He plays in the tennis tournament. | -
goal | n | the area where you score; a point scored | دروازه؛ گل | He scored a goal. | c:football goal
racket | n | equipment for hitting a ball in tennis | راکت | Bring your racket. | w:Racket_(sports_equipment)
net | n | material with holes used in sport | تور | The ball hit the net. | c:tennis net
ball | n | a round object used in games | توپ | Throw the ball to me. | w:Ball
cinema | n | a place where films are shown | سینما | Let's go to the cinema. | w:Movie_theater
concert | n | a live music performance | کنسرت | We went to a rock concert. | w:Concert
theatre | n | a building where plays are performed | تئاتر | The theatre was full. | w:Theatre
festival | n | a special event with music or food | جشنواره | The festival lasts a week. | c:music festival
picnic | n | a meal eaten outdoors | پیک‌نیک | We had a picnic in the park. | w:Picnic
playground | n | an outdoor area for children to play | زمین بازی | The children are in the playground. | w:Playground
yoga | n | exercises for body and mind | یوگا | I do yoga every morning. | w:Yoga
dancing | n | moving to music | رقص | She loves dancing. | w:Dance

## City and services
post office | n | a place where you send letters and parcels | اداره‌ی پست | I'm going to the post office. | c:post office building
bank | n | a place that keeps and lends money | بانک | I need to go to the bank. | c:bank building
town hall | n | the main building of a local government | شهرداری | The town hall is in the square. | w:Town_hall
police station | n | the office of the police | کلانتری | Report the theft at the police station. | c:police station building
fire station | n | a building for fire engines and fire fighters | ایستگاه آتش‌نشانی | The fire station is nearby. | w:Fire_station
launderette | n | a shop with washing machines you pay to use | خشک‌شویی سلف‌سرویس | I washed my clothes at the launderette. | c:launderette
hairdresser | n | a person who cuts hair | آرایشگر | I'm booking the hairdresser. | c:hairdresser salon
barber | n | a person who cuts men's hair | آرایشگر مردانه | He went to the barber. | c:barber shop
car park | n | an area for leaving cars | پارکینگ | The car park is full. | c:car park
pavement | n | a path for pedestrians beside a road | پیاده‌رو | Walk on the pavement. | w:Sidewalk
pedestrian | n | a person who walks | عابر پیاده | Pedestrians have priority here. | c:pedestrians street
junction | n | a place where roads meet | تقاطع | Turn left at the junction. | c:road junction
traffic jam | n | a line of vehicles that cannot move | ترافیک سنگین | We were stuck in a traffic jam. | c:traffic jam
crossroads | n | a place where two roads cross | چهارراه | Go straight through the crossroads. | w:Intersection_(road)
skyscraper | n | a very tall building | آسمان‌خراش | The city is full of skyscrapers. | w:Skyscraper
suburb | n | an area on the edge of a city | حومه | They live in a quiet suburb. | w:Suburb
village | n | a small community in the countryside | روستا | He grew up in a village. | w:Village
countryside | n | land outside towns and cities | حومه‌ی روستایی، طبیعت | I love the countryside. | w:Countryside
monument | n | a structure built to remember something | بنای یادبود | The monument is in the park. | w:Monument
fountain | n | a structure that shoots water into the air | فواره | Meet me by the fountain. | w:Fountain
bin | n | a container for rubbish | سطل زباله | Put it in the bin. | c:rubbish bin street
square | n | an open area in a town | میدان | The market is in the main square. | w:Town_square
market | n | a place where goods are sold from stalls | بازار | I buy vegetables at the market. | w:Marketplace
bus station | n | a place where long-distance buses stop | ایستگاه اتوبوس‌های شهری | The bus station is near the centre. | c:bus station
railway station | n | a place where trains stop | ایستگاه راه‌آهن | Meet me at the railway station. | w:Train_station
church | n | a Christian place of worship | کلیسا | The church has a tall tower. | w:Church_(building)
mosque | n | a Muslim place of worship | مسجد | The mosque is beautifully decorated. | w:Mosque
park | n | a public green area | پارک | We walk in the park. | w:Park
zoo | n | a place where wild animals are kept | باغ‌وحش | The children loved the zoo. | w:Zoo
fire engine | n | a vehicle used by fire fighters | ماشین آتش‌نشانی | A fire engine rushed past. | w:Fire_engine

## Technology and communication
laptop | n | a portable computer | لپ‌تاپ | I work on my laptop. | w:Laptop
tablet computer | n | a flat portable touch-screen computer | تبلت | She reads on a tablet. | w:Tablet_computer
smartphone | n | a mobile phone that works like a computer | گوشی هوشمند | He checked his smartphone. | w:Smartphone
charger | n | a device for recharging a battery | شارژر | I forgot my charger. | w:Battery_charger
headphones | n | speakers worn over the ears | هدفون | Wear headphones on the train. | w:Headphones
keyboard | n | a set of keys for typing | کیبورد | The keyboard is wireless. | w:Computer_keyboard
computer mouse | n | a device you move to control a cursor | موس | Click with the mouse. | w:Computer_mouse
screen | n | the flat surface where images appear | صفحه‌نمایش | The screen is cracked. | c:computer screen
router | n | a device that connects you to the internet | روتر | Restart the router. | w:Router_(computing)
wifi | n | wireless internet connection | وای‌فای | Is there wifi in the hotel? | w:Wi-Fi
download | v | to copy a file from the internet | دانلود کردن | Download the app. | -
password | n | a secret word that lets you log in | رمز عبور | Don't share your password. | w:Password
email | n | a message sent by computer | ایمیل | I'll send you an email. | -
attachment | n | a file sent with an email | پیوست | Open the attachment. | -
website | n | a place on the internet with pages of information | وب‌سایت | Visit our website. | -
social media | n | websites for sharing posts and messages | شبکه‌های اجتماعی | He spends hours on social media. | -
text message | n | a short written message sent by phone | پیامک | I sent him a text message. | -
voicemail | n | a recorded phone message | پیام صوتی | Leave a voicemail. | -
camera | n | a device for taking photographs | دوربین | Bring your camera. | w:Camera
battery | n | a device that stores electricity | باتری | The battery is flat. | w:Battery_(electricity)
cable | n | a thick wire covered in plastic | کابل | Plug the cable in. | w:Electrical_cable
socket | n | a place on a wall where you plug in a device | پریز | The socket is behind the desk. | w:AC_power_plugs_and_sockets
remote control | n | a device for controlling a TV from a distance | کنترل از راه دور | Where's the remote control? | w:Remote_control
television | n | a device for watching programmes | تلویزیون | Turn off the television. | w:Television
radio | n | a device for listening to broadcasts | رادیو | I listen to the radio in the car. | w:Radio
telephone | n | a device for speaking to people far away | تلفن | The telephone rang. | w:Telephone
website address | n | the text you type to reach a web page | آدرس وب‌سایت | Write down the website address. | -

## Family and people
grandparents | n | the parents of your parents | پدربزرگ و مادربزرگ | I visit my grandparents on Sundays. | c:grandparents with grandchildren
cousin | n | the child of your aunt or uncle | پسرعمو، دخترعمو، پسرخاله، دخترخاله | My cousin lives in Canada. | -
uncle | n | the brother of your parent | عمو، دایی | My uncle is a pilot. | -
aunt | n | the sister of your parent | عمه، خاله | My aunt makes great cakes. | -
nephew | n | the son of your brother or sister | پسر برادر یا خواهر | Her nephew is five. | -
niece | n | the daughter of your brother or sister | دختر برادر یا خواهر | His niece loves drawing. | -
twins | n | two children born at the same time | دوقلوها | They are identical twins. | c:twins children
toddler | n | a very young child learning to walk | کودک نوپا | The toddler took his first steps. | w:Toddler
teenager | n | a person aged 13 to 19 | نوجوان | A teenager needs sleep. | c:teenagers
adult | n | a fully grown person | بزرگسال | Tickets cost ten pounds for adults. | -
guest | n | a person invited to your home | مهمان | We have guests tonight. | -
host | n | a person who invites guests | میزبان | The host welcomed everyone. | -
couple | n | two people in a relationship | زوج | The couple got married in June. | c:couple
relative | n | a member of your family | خویشاوند | Many relatives came to the wedding. | -
roommate | n | a person you share a room or flat with | هم‌اتاقی | My roommate is a student. | -
babysitter | n | a person who looks after children for pay | پرستار بچه | We hired a babysitter. | w:Babysitter
stranger | n | a person you do not know | غریبه | Don't talk to strangers. | -
fiancé | n | a man engaged to be married | نامزد (مرد) | She introduced her fiancé. | -
wedding | n | a marriage ceremony | عروسی | We were invited to a wedding. | w:Wedding
birthday | n | the day of the year you were born | تولد | Happy birthday! | c:birthday cake candles

## Fruit
apple | n | a round fruit, red, green or yellow | سیب | |
banana | n | a long curved yellow fruit | موز | |
orange | n | a round juicy citrus fruit | پرتقال | | w:Orange_(fruit)
lemon | n | a sour yellow citrus fruit | لیمو ترش | | w:Lemon
lime | n | a small green citrus fruit | لیمو سبز | | w:Lime_(fruit)
grapefruit | n | a large sour yellow citrus fruit | گریپ‌فروت | |
mandarin | n | a small sweet orange | نارنگی | | w:Mandarin_orange
pear | n | a sweet fruit, narrow at the top | گلابی | | w:Pear
peach | n | a soft round fruit with fuzzy skin | هلو | |
plum | n | a small soft purple fruit | آلو | | w:Plum
apricot | n | a small orange-yellow fruit | زردآلو | |
cherry | n | a small round red fruit | گیلاس | | w:Cherry
strawberry | n | a small red juicy fruit | توت‌فرنگی | |
raspberry | n | a soft red berry | تمشک | |
blueberry | n | a small dark blue berry | بلوبری | |
blackberry | n | a soft dark purple berry | شاه‌توت وحشی | | w:Blackberry
cranberry | n | a small sour red berry | کرن‌بری | |
grape | n | a small juicy fruit that grows in bunches | انگور | |
melon | n | a large sweet fruit with many seeds | خربزه | | w:Melon
watermelon | n | a large green fruit with red flesh | هندوانه | |
pineapple | n | a large tropical fruit with spiky skin | آناناس | |
mango | n | a sweet tropical fruit with a large stone | انبه | |
papaya | n | a tropical fruit with orange flesh | پاپایا | |
kiwi | n | a small green fruit with brown fuzzy skin | کیوی | | w:Kiwifruit
pomegranate | n | a round red fruit full of seeds | انار | |
fig | n | a soft sweet fruit with many seeds | انجیر | | w:Common_fig
date | n | a sweet brown fruit of the date palm | خرما | | c:dates fruit
coconut | n | a large hard-shelled tropical fruit | نارگیل | |
avocado | n | a green fruit with creamy flesh | آووکادو | |
olive | n | a small green or black fruit used for oil | زیتون | |
passion fruit | n | a purple tropical fruit with juicy pulp | میوه‌ی شور (پشن‌فروت) | | c:passion fruit
guava | n | a tropical fruit with pink or white flesh | گواوا | |
lychee | n | a small sweet fruit with rough red skin | لیچی | |
nectarine | n | a smooth-skinned kind of peach | شلیل | |
persimmon | n | a sweet orange fruit | خرمالو | |
gooseberry | n | a small sour green berry | انگور فرنگی | |
raisin | n | a dried grape | کشمش | |
prune | n | a dried plum | آلو خشک | | w:Prune
bunch of grapes | n | a cluster of grapes | خوشه‌ی انگور | | c:bunch of grapes
fruit salad | n | a dish of mixed chopped fruit | سالاد میوه | |
orchard | n | a field where fruit trees grow | باغ میوه | |

## Vegetables and herbs
carrot | n | a long orange root vegetable | هویج | |
potato | n | a round vegetable that grows underground | سیب‌زمینی | |
sweet potato | n | an orange root vegetable that tastes sweet | سیب‌زمینی شیرین | |
onion | n | a round vegetable with a strong smell | پیاز | |
garlic | n | a strong-smelling bulb used in cooking | سیر | |
tomato | n | a soft red fruit eaten as a vegetable | گوجه‌فرنگی | |
cucumber | n | a long green vegetable eaten raw | خیار | |
lettuce | n | a green leafy salad vegetable | کاهو | |
cabbage | n | a large round leafy vegetable | کلم | |
cauliflower | n | a vegetable with a white flower head | گل‌کلم | |
broccoli | n | a green vegetable with tiny flower heads | کلم بروکلی | |
spinach | n | a dark green leafy vegetable | اسفناج | |
pea | n | a small round green seed eaten as a vegetable | نخود فرنگی | |
bean | n | a seed or pod eaten as a vegetable | لوبیا | | w:Bean
green bean | n | a long thin green pod | لوبیا سبز | |
sweetcorn | n | yellow grains of maize eaten as a vegetable | ذرت شیرین | | w:Sweet_corn
pepper | n | a hollow red, green or yellow vegetable | فلفل دلمه‌ای | | w:Bell_pepper
chilli | n | a small hot pepper | فلفل تند | | w:Chili_pepper
aubergine | n | a large purple vegetable | بادمجان | | w:Eggplant
courgette | n | a long green summer squash | کدو سبز | | w:Zucchini
pumpkin | n | a large round orange vegetable | کدو حلوایی | |
mushroom | n | a fungus eaten as a vegetable | قارچ | |
celery | n | a vegetable with long crisp stalks | کرفس | |
leek | n | a long white and green onion-like vegetable | تره‌فرنگی | |
radish | n | a small round red root eaten raw | تربچه | |
beetroot | n | a dark red root vegetable | چغندر | |
turnip | n | a round white root vegetable | شلغم | |
asparagus | n | a vegetable with thin green stems | مارچوبه | |
ginger | n | a hot-tasting root used in cooking | زنجبیل | |
spring onion | n | a young onion with a long green stem | پیازچه | | c:spring onions
parsley | n | a green herb used in cooking | جعفری | |
mint | n | a fresh-tasting herb | نعناع | |
basil | n | a sweet-smelling herb | ریحان | |
coriander | n | a herb with a strong flavour | گشنیز | | w:Coriander
okra | n | a green pod vegetable | بامیه | |
kale | n | a dark leafy cabbage | کلم کیل | |
lentil | n | a small dried seed used in soups | عدس | |
chickpea | n | a round pale seed used in hummus | نخود | |
herb | n | a plant used for flavour or medicine | سبزی معطر، گیاه دارویی | | c:fresh herbs
spice | n | a strong-tasting substance from plants | ادویه | | c:spices

## Animals
dog | n | a common pet that barks | سگ | | w:Dog
cat | n | a small furry pet that purrs | گربه | | w:Cat
pig | n | a farm animal kept for meat | خوک | | w:Pig
hen | n | a female chicken | مرغ ماده | | c:hen
chicken | n | a bird kept for eggs and meat | مرغ، جوجه | | w:Chicken
duck | n | a water bird with a flat beak | اردک | | w:Duck
goose | n | a large water bird | غاز | | w:Goose
turkey | n | a large bird eaten at Christmas | بوقلمون | | w:Turkey_(bird)
donkey | n | an animal like a small horse with long ears | الاغ | | w:Donkey
camel | n | a desert animal with humps | شتر | | w:Camel
lion | n | a large wild cat with a mane | شیر | | w:Lion
tiger | n | a large wild cat with stripes | ببر | | w:Tiger
elephant | n | a very large animal with a trunk | فیل | | w:Elephant
giraffe | n | a very tall animal with a long neck | زرافه | | w:Giraffe
zebra | n | a striped wild horse | گورخر | | w:Zebra
monkey | n | a clever climbing animal | میمون | | w:Monkey
gorilla | n | the largest ape | گوریل | | w:Gorilla
kangaroo | n | an Australian animal that jumps | کانگورو | | w:Kangaroo
panda | n | a black and white bear from China | پاندا | | w:Giant_panda
leopard | n | a spotted wild cat | پلنگ | | w:Leopard
cheetah | n | the fastest land animal | یوزپلنگ | | w:Cheetah
hippopotamus | n | a large African river animal | اسب آبی | | w:Hippopotamus
rhinoceros | n | a large animal with horns on its nose | کرگدن | | w:Rhinoceros
crocodile | n | a large reptile living in rivers | تمساح | | w:Crocodile
squirrel | n | a small climbing animal with a bushy tail | سنجاب | | w:Squirrel
hedgehog | n | a small animal covered in spines | خارپشت | | w:Hedgehog
mouse | n | a small rodent | موش | | w:Mouse
rat | n | a large rodent | موش صحرایی | | w:Rat
bat | n | a small flying mammal | خفاش | | w:Bat
otter | n | a swimming animal that eats fish | سمور آبی | | w:Otter
seal | n | a sea animal with flippers | فُک | | c:seal animal
whale | n | the largest sea mammal | نهنگ | | w:Whale
octopus | n | a sea animal with eight arms | هشت‌پا | | w:Octopus
jellyfish | n | a soft sea animal that can sting | عروس دریایی | | w:Jellyfish
crab | n | a sea animal with claws | خرچنگ | | w:Crab
lobster | n | a large sea animal with claws | خرچنگ دراز | | w:Lobster
starfish | n | a flat sea animal shaped like a star | ستاره‌ی دریایی | | w:Starfish
penguin | n | a bird that cannot fly and lives in cold places | پنگوئن | | w:Penguin
swan | n | a large white water bird | قو | | w:Swan
seagull | n | a grey and white bird living near the sea | مرغ دریایی | | w:Gull
pigeon | n | a grey bird common in cities | کبوتر | | w:Pigeon
sparrow | n | a small brown bird | گنجشک | | w:Sparrow
crow | n | a large black bird | کلاغ | | w:Crow
peacock | n | a bird with a colourful fan-shaped tail | طاووس | | w:Peafowl
flamingo | n | a tall pink bird | فلامینگو | | w:Flamingo
ostrich | n | a very large bird that cannot fly | شترمرغ | | w:Ostrich
lizard | n | a small reptile with four legs | مارمولک | | w:Lizard
tortoise | n | a slow land animal with a shell | لاک‌پشت خشکی‌زی | | w:Tortoise
spider | n | a small animal with eight legs that spins webs | عنکبوت | | w:Spider
mosquito | n | a small flying insect that bites | پشه | | w:Mosquito
fly | n | a small flying insect | مگس | | w:Fly
wasp | n | a flying insect with a painful sting | زنبور (وسپ) | | w:Wasp
ladybird | n | a small red beetle with black spots | کفشدوزک | | w:Coccinellidae
snail | n | a slow animal with a shell | حلزون | | w:Snail
worm | n | a long soft animal without legs | کرم | | w:Earthworm
goldfish | n | a small orange pet fish | ماهی قرمز | | w:Goldfish
salmon | n | a large fish that swims up rivers | ماهی آزاد | | w:Salmon
hamster | n | a small furry pet rodent | همستر | | w:Hamster
puppy | n | a young dog | توله‌سگ | | w:Puppy
kitten | n | a young cat | بچه‌گربه | | w:Kitten
bull | n | an adult male cow | گاو نر | | w:Bull
lamb | n | a young sheep | بره | | w:Lamb_and_mutton
calf | n | a young cow | گوساله | | w:Calf
foal | n | a young horse | کره‌اسب | | w:Foal
pet | n | an animal kept at home | حیوان خانگی | | c:pets dog cat
wildlife | n | wild animals and plants | حیات وحش | | c:wildlife animals
bird | n | an animal with feathers and wings | پرنده | | w:Bird
fish | n | an animal that lives and breathes in water | ماهی | | w:Fish
insect | n | a small animal with six legs | حشره | | w:Insect
nest | n | a home built by birds | لانه | | w:Bird_nest
egg | n | an oval object laid by birds | تخم‌مرغ، تخم | | c:chicken egg
wing | n | the part of a bird used for flying | بال | | c:bird wing
tail | n | the part at the back of an animal | دم | | c:animal tail
paw | n | the foot of an animal with claws | پنجه‌ی حیوان | | c:dog paw
feather | n | one of the light parts covering a bird | پَر | | w:Feather
horn | n | a hard pointed part on an animal's head | شاخ | | c:animal horns

## Kitchen items
toaster | n | a machine that browns bread | توستر | | w:Toaster
blender | n | a machine that mixes food into liquid | مخلوط‌کن | | w:Blender
rice cooker | n | an appliance for cooking rice | پلوپز | | w:Rice_cooker
coffee machine | n | a machine that makes coffee | قهوه‌ساز | | c:coffee machine
teapot | n | a pot for making tea | قوری | | w:Teapot
cup | n | a small bowl with a handle for hot drinks | فنجان | | c:cup of tea
mug | n | a large cup with straight sides | لیوان دسته‌دار | | w:Mug
glass | n | a container made of glass for drinks | لیوان (شیشه‌ای) | | c:drinking glass
jug | n | a container with a handle for pouring liquids | پارچ | | w:Jug
tray | n | a flat object for carrying food and drinks | سینی | | c:serving tray
tin opener | n | a tool for opening cans | قوطی‌باز | | w:Can_opener
bottle opener | n | a tool for opening bottles | درب‌بازکن | | w:Bottle_opener
grater | n | a tool for shredding food | رنده | | w:Grater
whisk | n | a tool for beating eggs or cream | همزن دستی | | w:Whisk
ladle | n | a large spoon for serving soup | ملاقه | | w:Ladle_(spoon)
spatula | n | a flat tool for turning food | کفگیر تخت | | w:Spatula
rolling pin | n | a tool for flattening dough | وردنه | | w:Rolling_pin
colander | n | a bowl with holes for draining food | آبکش | | w:Colander
oven glove | n | a thick glove for hot dishes | دستکش فر | | c:oven glove
apron | n | a cloth worn over clothes while cooking | پیش‌بند | | w:Apron
tablecloth | n | a cloth covering a table | رومیزی | | w:Tablecloth
napkin | n | a piece of cloth or paper used at meals | دستمال سفره | | w:Napkin
teaspoon | n | a small spoon for tea | قاشق چای‌خوری | | w:Teaspoon
chopsticks | n | thin sticks used for eating | چوب‌های غذاخوری | | w:Chopsticks
sink | n | a basin for washing dishes | سینک ظرفشویی | | c:kitchen sink
tap | n | a device that controls water flow | شیر آب | | w:Tap_(valve)
saucer | n | a small plate placed under a cup | نعلبکی | | w:Saucer
jar | n | a glass container with a lid | شیشه‌ی دربدار | | w:Jar
lid | n | a cover for a pot or box | درپوش | | c:pot lid
bottle | n | a container with a narrow neck | بطری | | w:Bottle
can | n | a metal container for food or drink | قوطی | | c:tin can
box | n | a container with straight sides | جعبه | | c:cardboard box
bag | n | a soft container for carrying things | کیف، کیسه | | c:shopping bag
cooker | n | an appliance for cooking with burners | اجاق گاز | | w:Gas_stove
freezer | n | a machine that keeps food frozen | فریزر | | w:Freezer
kettle | n | a container for boiling water | کتری برقی | | w:Electric_kettle

## Bathroom, bedroom and cleaning
toilet | n | a bowl-shaped fixture for the body's waste | توالت فرنگی | | w:Toilet
shower | n | a spray of water for washing | دوش | | c:shower bathroom
towel | n | a cloth for drying | حوله | | w:Towel
soap | n | a substance for washing | صابون | | w:Soap
shampoo | n | a liquid soap for washing hair | شامپو | | w:Shampoo
toothbrush | n | a small brush for cleaning teeth | مسواک | | w:Toothbrush
toothpaste | n | a paste for cleaning teeth | خمیردندان | | w:Toothpaste
razor | n | a tool for shaving | ریش‌تراش | | w:Razor
comb | n | a flat tool with teeth for hair | شانه | | w:Comb
hairbrush | n | a brush for hair | برس مو | | c:hairbrush
hairdryer | n | a machine that dries hair with hot air | سشوار | | w:Hair_dryer
tissue | n | a soft paper handkerchief | دستمال کاغذی | | c:tissue box
sponge | n | a soft material that soaks up water | اسفنج | | w:Sponge_(tool)
bucket | n | an open container with a handle | سطل | | w:Bucket
mop | n | a tool with a long handle for washing floors | موپ | | w:Mop
broom | n | a brush with a long handle for sweeping | جارو | | w:Broom
dustpan | n | a flat scoop for picking up dust | خاک‌انداز | | w:Dustpan
bed | n | a piece of furniture for sleeping | تخت | | w:Bed
pillow | n | a soft cushion for your head | بالش | | w:Pillow
duvet | n | a thick soft cover for a bed | لحاف | | w:Duvet
sheet | n | a thin cloth that covers a mattress | ملافه | | c:bed sheet
alarm clock | n | a clock that wakes you up | ساعت زنگ‌دار | | w:Alarm_clock
coat hanger | n | a frame for hanging clothes | چوب‌لباسی | | c:coat hanger
slippers | n | soft shoes worn indoors | دمپایی | | w:Slipper
dressing gown | n | a long loose robe worn after a bath | حوله‌ی تن‌پوش | | w:Robe
laundry basket | n | a basket for dirty clothes | سبد رخت‌چرک | | c:laundry basket
washing line | n | a rope for hanging wet clothes | بند رخت | | c:washing line clothes
clothes peg | n | a small clip for hanging washing | گیره‌ی لباس | | w:Clothespin
iron | n | a hot tool for smoothing clothes | اتو | | w:Clothes_iron
toilet paper | n | soft paper for the toilet | دستمال توالت | | w:Toilet_paper
bath mat | n | a small mat to stand on after a bath | کفپوش حمام | | c:bath mat
plunger | n | a rubber tool for unblocking pipes | پمپ لوله‌بازکن | | w:Plunger
rubbish | n | things that you throw away | زباله | | c:rubbish bags street
bin bag | n | a plastic bag for rubbish | کیسه‌ی زباله | | c:bin bags
hook | n | a curved piece of metal for hanging things | قلاب | | c:wall hook

## Tools, garden and the house
picture frame | n | a border round a photograph | قاب عکس | | w:Picture_frame
vase | n | a container for flowers | گلدان | | w:Vase
clock | n | an instrument that shows the time | ساعت (دیواری) | | w:Clock
fireplace | n | a place in a wall for a fire | شومینه | | w:Fireplace
rug | n | a small carpet | قالیچه | | w:Rug
coffee table | n | a low table in a living room | میز جلومبلی | | w:Coffee_table
dining table | n | a table for meals | میز ناهارخوری | | c:dining table
stool | n | a seat without a back | چهارپایه | | w:Stool
bench | n | a long seat for several people | نیمکت | | c:park bench
ladder | n | a set of steps for climbing | نردبان | | w:Ladder
toolbox | n | a box for keeping tools | جعبه‌ابزار | | w:Toolbox
hammer | n | a tool for hitting nails | چکش | | w:Hammer
screwdriver | n | a tool for turning screws | پیچ‌گوشتی | | w:Screwdriver
drill | n | a power tool for making holes | دریل | | c:electric drill
saw | n | a tool with a toothed blade for cutting wood | اره | | w:Saw
nail | n | a thin metal spike hit with a hammer | میخ | | c:iron nails
screw | n | a metal pin with a spiral groove | پیچ | | c:screws hardware
paintbrush | n | a brush for painting | قلم‌مو | | w:Paintbrush
torch | n | a small hand-held electric light | چراغ‌قوه | | w:Flashlight
candle | n | a stick of wax with a wick | شمع | | w:Candle
matches | n | small sticks for lighting fires | کبریت | | w:Match
scissors | n | a tool with two blades for cutting paper | قیچی | | w:Scissors
sticky tape | n | clear tape used for sticking things | چسب نواری | | w:Adhesive_tape
glue | n | a sticky substance for joining things | چسب | | w:Adhesive
needle | n | a thin pointed tool for sewing | سوزن | | w:Sewing_needle
thread | n | a thin string used for sewing | نخ | | w:Thread_(yarn)
light bulb | n | a glass globe that gives light | لامپ | | w:Incandescent_light_bulb
plug | n | a device that connects equipment to electricity | دوشاخه | | c:electrical plug
extension lead | n | a long cable with several sockets | چندراهی برق | | c:extension lead
fan | n | a machine with blades that moves air | پنکه | | w:Mechanical_fan
heater | n | a machine that warms a room | بخاری | | c:electric heater
safe | n | a strong box for valuables | گاوصندوق | | w:Safe
doormat | n | a mat outside a door | پادری | | w:Doormat
letterbox | n | a box for receiving letters | صندوق پست | | w:Letter_box
gate | n | a door in a fence or wall | دروازه، در حیاط | | c:garden gate
chimney | n | a pipe that carries smoke out of a building | دودکش | | w:Chimney
roof | n | the top covering of a building | بام | | w:Roof
window | n | an opening in a wall with glass | پنجره | | w:Window
door | n | a movable barrier at an entrance | در | | w:Door
wall | n | a vertical side of a room or building | دیوار | | c:brick wall
floor | n | the surface you walk on indoors | کف | | c:wooden floor
lawnmower | n | a machine for cutting grass | چمن‌زن | | w:Lawn_mower
hose | n | a flexible pipe for water | شیلنگ | | w:Garden_hose
spade | n | a tool for digging | بیل | | w:Spade
rake | n | a garden tool for gathering leaves | چنگک باغبانی | | w:Rake_(tool)
watering can | n | a container for watering plants | آب‌پاش | | w:Watering_can
wheelbarrow | n | a small cart with one wheel | فرغون | | w:Wheelbarrow
shed | n | a small building for tools | انبار باغ | | c:garden shed
greenhouse | n | a glass building for growing plants | گلخانه | | w:Greenhouse
swing | n | a seat hanging on ropes that moves back and forth | تاب | | w:Swing_(seat)
bathroom | n | a room with a bath or shower | حمام | | c:bathroom
kitchen | n | a room for cooking | آشپزخانه | | c:kitchen interior
bedroom | n | a room for sleeping | اتاق خواب | | c:bedroom
living room | n | a room for relaxing | اتاق نشیمن | | c:living room
dining room | n | a room for eating meals | اتاق غذاخوری | | c:dining room
hall | n | the entrance area of a house | راهرو ورودی | | c:hallway house
fire extinguisher | n | a device for putting out small fires | کپسول آتش‌نشانی | | w:Fire_extinguisher
smoke alarm | n | a device that warns of smoke | دتکتور دود | | w:Smoke_detector
thermostat | n | a device that controls temperature | ترموستات | | w:Thermostat
electricity meter | n | a device that measures electricity used | کنتور برق | | w:Electricity_meter

## University and study
lecture hall | n | a large room where lectures are given | سالن سخنرانی | | c:lecture hall
lecturer | n | a teacher at a university | مدرس دانشگاه | The lecturer set a new assignment. | -
professor | n | a senior university teacher | استاد دانشگاه | | w:Professor
student | n | a person who is studying | دانشجو، دانش‌آموز | | c:students studying
undergraduate | n | a student working for a first degree | دانشجوی کارشناسی | | -
postgraduate | n | a student studying after a first degree | دانشجوی تحصیلات تکمیلی | | -
dissertation | n | a long piece of writing for a degree | پایان‌نامه | He is writing his dissertation. | -
thesis | n | a long essay written for a higher degree | رساله | | -
essay | n | a short piece of writing on a subject | مقاله (انشا) | Write a 500-word essay. | -
research | n | careful study of a subject | پژوهش | | -
reference | n | a source you mention; a letter about a person | منبع؛ توصیه‌نامه | You need a reference from your employer. | -
bibliography | n | a list of books used in a study | فهرست منابع | | -
plagiarism | n | copying someone's work as your own | سرقت علمی | Plagiarism is not allowed. | -
extension | n | extra time to finish work | تمدید مهلت | I asked for an extension. | -
grade | n | a mark given for work | نمره | | -
module | n | one unit of a course | درس، واحد درسی | | -
course | n | a series of lessons | دوره‌ی آموزشی | | -
syllabus | n | a list of topics in a course | سرفصل‌ها | | -
faculty | n | a department of a university | دانشکده | | -
department | n | a section of a university or company | بخش، گروه | | -
dean | n | a senior officer of a faculty | رئیس دانشکده | | -
admissions | n | the process of accepting students | پذیرش دانشجو | | -
student loan | n | money borrowed to pay for study | وام دانشجویی | | -
grant | n | money given for a particular purpose | کمک‌هزینه | | -
halls of residence | n | university buildings where students live | خوابگاه دانشگاه | | c:university halls of residence
student union | n | an organisation run by students | اتحادیه‌ی دانشجویی | | -
common room | n | a room where students relax | اتاق استراحت | | c:student common room
bookshop | n | a shop that sells books | کتاب‌فروشی | | c:bookshop
locker | n | a small cupboard with a lock | گنجه‌ی قفل‌دار | | w:Locker
projector | n | a machine that shows images on a screen | پروژکتور | | w:Video_projector
microscope | n | an instrument for seeing tiny things | میکروسکوپ | | w:Microscope
test tube | n | a glass tube used in experiments | لوله‌ی آزمایش | | w:Test_tube
experiment | n | a scientific test | آزمایش علمی | | c:science experiment lab
lab coat | n | a white coat worn in a laboratory | روپوش آزمایشگاه | | c:lab coat
graduation | n | a ceremony when you receive a degree | مراسم فارغ‌التحصیلی | | w:Graduation
gown | n | a long loose robe | ردا | | c:graduation gown
mortarboard | n | a flat square hat worn at graduation | کلاه فارغ‌التحصیلی | | w:Square_academic_cap
diploma | n | a certificate of completing a course | دیپلم، گواهینامه | | w:Diploma
transcript | n | an official record of a student's marks | ریزنمرات | | -
attendance | n | being present at an event or class | حضور | Attendance is compulsory. | -
presentation | n | a talk showing information to a group | ارائه | | c:business presentation
group project | n | a task done by a team of students | پروژه‌ی گروهی | | -
poster | n | a large printed notice or picture | پوستر | | w:Poster
exam hall | n | a large room where exams take place | سالن امتحان | | c:examination hall
invigilator | n | a person who supervises an exam | ناظر امتحان | | -
revision | n | studying again before an exam | مرور برای امتحان | | -
pen | n | an instrument for writing with ink | خودکار | | w:Pen
pencil | n | a thin wooden stick for writing | مداد | | w:Pencil
ruler | n | a flat strip for drawing straight lines | خط‌کش | | w:Ruler
rubber | n | a small piece used to remove pencil marks | پاک‌کن | | w:Eraser
sharpener | n | a tool for making a pencil pointed | مدادتراش | | w:Pencil_sharpener
pencil case | n | a small bag for pens and pencils | جامدادی | | c:pencil case
schoolbag | n | a bag for carrying schoolbooks | کیف مدرسه | | c:school bag
blackboard | n | a dark board for writing on with chalk | تخته‌سیاه | | w:Blackboard
chalk | n | a soft white stick for writing on a blackboard | گچ | | w:Chalk
globe | n | a model of the earth | کره‌ی جغرافیایی | | w:Globe
atlas | n | a book of maps | اطلس | | w:Atlas
exercise book | n | a book for students' written work | دفتر تمرین | | c:exercise book
worksheet | n | a sheet of questions for students | برگه‌ی تمرین | | -
folder | n | a cover for keeping papers | پوشه | | w:File_folder
paper clip | n | a small wire clip for holding papers | گیره‌ی کاغذ | | w:Paper_clip
highlighter | n | a pen with bright ink for marking text | ماژیک هایلایت | | w:Highlighter
calendar | n | a chart showing the days of the year | تقویم | | w:Calendar
diary | n | a book for writing daily plans or events | دفتر یادداشت روزانه | | c:diary notebook
headset | n | headphones with a microphone | هدست | | w:Headset_(audio)
memory stick | n | a small device for storing computer files | فلش مموری | | w:USB_flash_drive
laptop bag | n | a bag for carrying a laptop | کیف لپ‌تاپ | | c:laptop bag
study group | n | students who study together | گروه مطالعه | | -
research paper | n | a written report of research | مقاله‌ی پژوهشی | | -
lab report | n | a written account of an experiment | گزارش آزمایشگاه | | -
field trip | n | a visit to study things outside school | بازدید علمی | | c:school field trip
summer school | n | a course held during the summer | کلاس تابستانی | | -
evening class | n | a lesson held after work | کلاس شبانه | | -
online course | n | a course taken on the internet | دوره‌ی آنلاین | | -
distance learning | n | studying away from the classroom | آموزش از راه دور | | -
language school | n | a school that teaches languages | آموزشگاه زبان | | -
nursery | n | a school for very young children | مهدکودک | | c:nursery school
primary school | n | a school for children aged 5 to 11 | مدرسه‌ی ابتدایی | | c:primary school
secondary school | n | a school for children aged 11 to 18 | دبیرستان | | c:secondary school building
university | n | a place for higher education | دانشگاه | | w:University
college | n | a place for further education | کالج، آموزشکده | | w:College
kindergarten | n | a school for children under six | کودکستان | | w:Kindergarten

## More travel and transport
aeroplane | n | a flying vehicle with wings | هواپیما | | w:Airplane
helicopter | n | an aircraft with rotating blades | هلیکوپتر | | w:Helicopter
airline | n | a company that flies passengers | شرکت هواپیمایی | | -
pilot | n | a person who flies a plane | خلبان | | c:airline pilot cockpit
flight attendant | n | a person who looks after passengers on a plane | مهماندار هواپیما | | c:flight attendant
seat belt | n | a strap that holds you in your seat | کمربند ایمنی | | w:Seat_belt
window seat | n | a seat next to the window | صندلی کنار پنجره | | c:airplane window seat
aisle seat | n | a seat next to the passage | صندلی کنار راهرو | | c:aisle seat airplane
boarding gate | n | the exit where you board a plane | گیت سوار شدن | | c:airport boarding gate
baggage claim | n | where you collect your bags | محل دریافت بار | | c:baggage claim carousel
luggage trolley | n | a cart for carrying bags | چرخ حمل بار | | c:airport luggage trolley
security check | n | a search of passengers and bags | بازرسی امنیتی | | c:airport security check
passport control | n | the place where passports are checked | کنترل گذرنامه | | c:passport control
duty-free shop | n | a shop selling goods without tax | فروشگاه آزاد (دیوتی‌فری) | | c:duty free shop airport
currency exchange | n | a place to change money | صرافی | | c:currency exchange office
lost property | n | things that people have lost and left | اموال گم‌شده | | c:lost property office
information desk | n | a desk where you can ask questions | میز اطلاعات | | c:information desk
ticket office | n | a place where tickets are sold | باجه‌ی فروش بلیت | | c:ticket office
ticket machine | n | a machine that sells tickets | دستگاه فروش بلیت | | c:ticket machine
season ticket | n | a ticket valid for many journeys | بلیت فصلی | | -
single ticket | n | a ticket for a one-way journey | بلیت یک‌طرفه | | -
carriage | n | a section of a train for passengers | واگن | | c:train carriage
compartment | n | a separate section of a train | کوپه | | c:train compartment
sleeper train | n | a train with beds | قطار خوابدار | | c:sleeper train
express train | n | a fast train that stops rarely | قطار سریع‌السیر | | c:express train
high-speed train | n | a very fast modern train | قطار پرسرعت | | w:High-speed_rail
level crossing | n | a place where a road crosses a railway | تقاطع راه‌آهن با جاده | | w:Level_crossing
conductor | n | a person who checks tickets on a train | بلیت‌کنترل | | c:train conductor
passenger | n | a person who travels in a vehicle | مسافر | | -
cruise ship | n | a large ship for holidays | کشتی کروز | | w:Cruise_ship
lifejacket | n | a jacket that keeps you afloat | جلیقه‌ی نجات | | w:Personal_flotation_device
deck | n | the floor of a ship | عرشه | | c:ship deck
cabin | n | a small room on a ship | کابین | | c:ship cabin
port | n | a harbour where ships load and unload | بندر | | w:Port
anchor | n | a heavy metal object that holds a ship | لنگر | | w:Anchor
lighthouse | n | a tower with a light to guide ships | فانوس دریایی | | w:Lighthouse
yacht | n | a large boat for pleasure | قایق تفریحی (بادبانی) | | w:Yacht
canoe | n | a light narrow boat moved with paddles | قایق پارویی | | w:Canoe
sailing boat | n | a boat with sails | قایق بادبانی | | c:sailing boat
speedboat | n | a fast motor boat | قایق تندرو | | w:Motorboat
car hire | n | renting a car | کرایه‌ی ماشین | | c:car hire
satnav | n | a device that gives driving directions | ناوبری (جی‌پی‌اس) | | w:Automotive_navigation_system
road sign | n | a sign giving information to drivers | تابلوی راهنمایی | | w:Traffic_sign
speed limit | n | the highest legal speed | محدودیت سرعت | | c:speed limit sign
petrol | n | fuel for cars | بنزین | | w:Gasoline
diesel | n | a heavy fuel for some engines | گازوئیل | | w:Diesel_fuel
charging point | n | a place to charge an electric car | ایستگاه شارژ | | c:electric car charging point
puncture | n | a hole in a tyre | پنچری | | c:flat tyre puncture
spare tyre | n | an extra tyre kept in a car | لاستیک زاپاس | | w:Spare_tire
breakdown | n | when a vehicle stops working | خرابی خودرو | | c:car breakdown
motorbike | n | a two-wheeled vehicle with an engine | موتورسیکلت | | w:Motorcycle
scooter | n | a small motorbike | اسکوتر | | w:Motor_scooter
lorry | n | a large vehicle for carrying goods | کامیون | | w:Truck
van | n | a vehicle for carrying goods | وانت، ون | | w:Van
minibus | n | a small bus | مینی‌بوس | | w:Minibus
coach | n | a comfortable bus for long journeys | اتوبوس بین‌شهری | | c:coach bus
caravan | n | a vehicle you can live in, pulled by a car | کاروان (ترلی) | | w:Caravan_(towed_trailer)
rickshaw | n | a small carriage pulled by a person or motorbike | ریکشا | | w:Rickshaw
cable car | n | a cabin carried by a wire up a mountain | تله‌کابین | | w:Aerial_tramway
escalator | n | a moving staircase | پله‌برقی | | w:Escalator
travel agent | n | a person who arranges holidays | آژانس مسافرتی | | c:travel agent
itinerary | n | a plan of a journey | برنامه‌ی سفر | | -
guidebook | n | a book with information for tourists | کتاب راهنمای سفر | | w:Guide_book
phrasebook | n | a book of useful phrases for travellers | کتاب عبارات رایج | | w:Phrasebook
travel insurance | n | insurance that covers problems on trips | بیمه‌ی مسافرتی | | -
hand luggage | n | a small bag taken onto a plane | بار دستی | | c:hand luggage
excess baggage | n | luggage over the weight allowed | اضافه‌بار | | -
luggage label | n | a tag showing the owner of a bag | برچسب چمدان | | c:luggage tag
rucksack | n | a large bag carried on the back | کوله‌پشتی بزرگ | | w:Backpack
sleeping bag | n | a warm bag for sleeping outdoors | کیسه‌خواب | | w:Sleeping_bag
compass | n | an instrument that shows direction | قطب‌نما | | w:Compass
binoculars | n | glasses for seeing distant things | دوربین دوچشمی | | w:Binoculars
tripod | n | a three-legged stand for a camera | سه‌پایه | | w:Tripod
guided tour | n | a visit led by a guide | تور هدایت‌شده | | c:guided tour
excursion | n | a short trip for pleasure | گشت (اکسکورشن) | | -
day trip | n | a visit that lasts one day | سفر یک‌روزه | | -
double-decker bus | n | a bus with two floors | اتوبوس دوطبقه | | w:Double-decker_bus
bed and breakfast | n | a place offering a room and breakfast | پانسیون (اتاق و صبحانه) | | c:bed and breakfast
guest house | n | a small private hotel | مهمان‌پذیر | | c:guest house
reservation | n | a booking | رزرو | | -
single room | n | a hotel room for one person | اتاق یک‌نفره | | c:hotel single room
double room | n | a hotel room for two people | اتاق دونفره | | c:hotel double room
minibar | n | a small fridge in a hotel room | مینی‌بار | | w:Minibar
room service | n | food brought to your hotel room | سرویس اتاق | | c:room service
key card | n | a plastic card that opens a door | کارت‌کلید | | w:Keycard_lock
sea view | n | a view of the sea from a window | منظره‌ی دریا | | c:hotel room sea view
porter | n | a person who carries luggage | باربر | | c:hotel porter luggage
check-out | n | leaving a hotel and paying | تسویه‌حساب و ترک هتل | | -
train | n | a line of carriages pulled by an engine | قطار | | w:Train
bus | n | a large vehicle carrying passengers | اتوبوس | | w:Bus
plane | n | an aircraft | هواپیما | | w:Airplane
boat | n | a small vessel for travelling on water | قایق | | w:Boat
ship | n | a large boat for the sea | کشتی | | w:Ship
car | n | a road vehicle with four wheels | ماشین | | w:Car
truck | n | a large road vehicle for goods | کامیون | | w:Truck
lane | n | a division of a road; a narrow road | خط عبور، کوچه | | c:road lane
road | n | a hard surface for vehicles | جاده | | w:Road
street | n | a road with buildings on both sides | خیابان | | w:Street
path | n | a narrow track for walking | مسیر پیاده | | w:Trail
tunnel | n | an underground passage | تونل | | w:Tunnel
one-way street | n | a street where traffic goes in one direction | خیابان یک‌طرفه | | c:one way street sign
parking meter | n | a machine you pay to park | پارکومتر | | w:Parking_meter
speed camera | n | a camera that records fast vehicles | دوربین کنترل سرعت | | w:Traffic_enforcement_camera
toll | n | money paid to use a road or bridge | عوارض | | c:toll booth
fuel | n | a substance burned for energy | سوخت | | -
gear | n | a part of an engine that changes speed | دنده | | c:car gear stick
steering wheel | n | a wheel used to steer a car | فرمان | | w:Steering_wheel
brake | n | a device for slowing a vehicle | ترمز | | w:Brake
tyre | n | a rubber ring round a wheel | لاستیک | | w:Tire
engine | n | a machine that makes a vehicle move | موتور | | w:Engine
bonnet | n | the cover over a car's engine | کاپوت | | w:Hood_(vehicle)
boot | n | the luggage space at the back of a car | صندوق عقب | | c:car boot trunk
windscreen | n | the front window of a car | شیشه‌ی جلو | | w:Windshield
number plate | n | a sign showing a car's registration number | پلاک | | w:Vehicle_registration_plate
seat | n | something to sit on | صندلی | | c:seat
direct flight | n | a flight with no stops | پرواز مستقیم | | -
connecting flight | n | a flight you change to after another | پرواز ترانزیت | | -
stopover | n | a short stay between two flights | توقف میانی | | -
jet lag | n | tiredness after a long flight across time zones | جت‌لگ | | -
return journey | n | the trip back | سفر برگشت | | -
journey | n | an act of travelling | سفر، مسیر | | -
trip | n | a short journey | سفر کوتاه | | -
voyage | n | a long journey by sea | سفر دریایی | | -
route | n | the way you take to get somewhere | مسیر | | c:route map

## Body and appearance
head | n | the top part of the body | سر | | c:human head
hair | n | the threads that grow on your head | مو | | c:human hair
face | n | the front part of the head | صورت | | c:human face portrait
forehead | n | the part of the face above the eyes | پیشانی | | c:human forehead
eyebrow | n | the line of hair above the eye | ابرو | | c:human eyebrow
eye | n | the organ you see with | چشم | | c:human eye close up
ear | n | the organ you hear with | گوش | | c:human ear
nose | n | the part of the face used for smelling | بینی | | c:human nose
mouth | n | the opening in the face for eating and speaking | دهان | | c:human mouth
lip | n | the soft edge of the mouth | لب | | c:human lips
tooth | n | a hard white part in the mouth | دندان | | c:human teeth smile
tongue | n | the soft part in the mouth for tasting | زبان | | c:human tongue
chin | n | the bottom part of the face | چانه | | c:human chin
cheek | n | the soft side of the face | گونه | | c:human cheek
neck | n | the part connecting the head to the body | گردن | | c:human neck
shoulder | n | the part where the arm joins the body | شانه | | c:human shoulder
arm | n | the part of the body from shoulder to hand | بازو | | c:human arm
elbow | n | the joint in the middle of the arm | آرنج | | c:human elbow
hand | n | the part at the end of the arm | دست | | c:human hand
finger | n | one of the five parts at the end of the hand | انگشت | | c:human fingers
thumb | n | the short thick finger | شست | | c:human thumb
chest | n | the front upper part of the body | سینه | | c:human chest
back | n | the rear part of the body | پشت، کمر | | c:human back
waist | n | the narrow part of the body above the hips | کمر (دور کمر) | | c:human waist
hip | n | the side of the body below the waist | لگن، باسن | | c:human hip
leg | n | the part of the body used for walking | پا (ساق و ران) | | c:human leg
knee | n | the joint in the middle of the leg | زانو | | c:human knee
ankle | n | the joint between foot and leg | مچ پا | | c:human ankle
foot | n | the part at the end of the leg | پا (کف پا) | | c:human foot
toe | n | one of the five parts at the end of the foot | انگشت پا | | c:human toes
heel | n | the back part of the foot | پاشنه | | c:human heel
skin | n | the outer covering of the body | پوست | | c:human skin
bone | n | a hard part of the skeleton | استخوان | | c:human bones skeleton
muscle | n | tissue that makes the body move | ماهیچه | | c:human muscles
heart | n | the organ that pumps blood | قلب | | w:Heart
lung | n | one of the two organs used for breathing | ریه | | w:Lung
brain | n | the organ inside the head used for thinking | مغز | | w:Brain
beard | n | hair growing on a man's chin | ریش | | w:Beard
moustache | n | hair growing above the lip | سبیل | | w:Moustache
wrinkle | n | a line on the skin | چروک | | c:wrinkles face
freckle | n | a small brown spot on the skin | کک‌ومک | | w:Freckle
tattoo | n | a design drawn permanently on skin | تتو | | w:Tattoo
glasses | n | lenses in a frame to help you see | عینک | | w:Glasses
contact lens | n | a thin lens worn on the eye | لنز تماسی | | w:Contact_lens
wig | n | artificial hair worn on the head | کلاه‌گیس | | w:Wig
makeup | n | colour put on the face | آرایش | | w:Cosmetics
lipstick | n | colour put on the lips | رژ لب | | w:Lipstick
perfume | n | a liquid with a pleasant smell | عطر | | w:Perfume

## Jobs and professions
doctor | n | a person who treats sick people | پزشک | | c:doctor
engineer | n | a person who designs machines or buildings | مهندس | | c:engineer at work
mechanic | n | a person who repairs machines and vehicles | مکانیک | | c:car mechanic
electrician | n | a person who fits electrical equipment | برقکار | | c:electrician at work
plumber | n | a person who fits and repairs water pipes | لوله‌کش | | c:plumber at work
carpenter | n | a person who makes things from wood | نجار | | c:carpenter working
builder | n | a person who constructs buildings | بنّا، ساختمان‌ساز | | c:builders construction site
farmer | n | a person who grows crops or keeps animals | کشاورز | | c:farmer in field
fisherman | n | a person who catches fish | ماهیگیر | | c:fisherman
driver | n | a person who drives a vehicle | راننده | | -
chef | n | a professional cook | سرآشپز | | c:chef cooking
waiter | n | a man who serves food in a restaurant | پیشخدمت (مرد) | | c:waiter restaurant
waitress | n | a woman who serves food in a restaurant | پیشخدمت (زن) | | c:waitress restaurant
cleaner | n | a person whose job is to clean | نظافتچی | | c:cleaner cleaning office
security guard | n | a person who protects a building | نگهبان | | c:security guard
police officer | n | a member of the police | افسر پلیس | | c:police officer
firefighter | n | a person who puts out fires | آتش‌نشان | | w:Firefighter
lawyer | n | a person who gives legal advice | وکیل | | c:lawyer
judge | n | a person who decides cases in court | قاضی | | c:judge court
accountant | n | a person who keeps financial records | حسابدار | | -
secretary | n | a person who does office work for a manager | منشی | | c:secretary office
receptionist | n | a person who greets visitors | مسئول پذیرش | | c:receptionist
journalist | n | a person who writes news | روزنامه‌نگار | | c:journalist
photographer | n | a person who takes photographs | عکاس | | c:photographer
artist | n | a person who creates art | هنرمند | | c:artist painting
musician | n | a person who plays music | موزیسین | | c:musician
actor | n | a person who performs in plays or films | بازیگر | | c:actor on stage
vet | n | a doctor for animals | دامپزشک | | c:veterinarian
pharmacist | n | a person who prepares and sells medicines | داروساز | | c:pharmacist
scientist | n | a person who studies science | دانشمند | | c:scientist laboratory
architect | n | a person who designs buildings | معمار | | c:architect
programmer | n | a person who writes computer programs | برنامه‌نویس | | c:computer programmer
shop assistant | n | a person who serves customers in a shop | فروشنده | | c:shop assistant
tailor | n | a person who makes clothes | خیاط | | c:tailor
postman | n | a person who delivers letters | نامه‌رسان | | c:postman
dustman | n | a person who collects rubbish | رفتگر، زباله‌جمع‌کن | | c:dustman refuse collector
gardener | n | a person who looks after gardens | باغبان | | c:gardener
painter | n | a person who paints walls or pictures | نقاش (ساختمان) | | c:house painter
baker | n | a person who makes bread | نانوا | | c:baker
soldier | n | a person in an army | سرباز | | c:soldier
lifeguard | n | a person who watches swimmers | نجات‌غریق | | w:Lifeguard
estate agent | n | a person who sells houses | مشاور املاک | | c:estate agent
bank clerk | n | a person who works in a bank | کارمند بانک | | c:bank clerk
librarian | n | a person who works in a library | کتابدار | | c:librarian
teacher | n | a person who teaches | معلم | | c:teacher classroom

## Food and drink
breakfast | n | the first meal of the day | صبحانه | | c:breakfast table
lunch | n | the meal in the middle of the day | ناهار | | c:lunch meal
dinner | n | the main meal of the day, usually in the evening | شام | | c:dinner table
cereal | n | a breakfast food made from grain | غلات صبحانه | | w:Breakfast_cereal
toast | n | bread that has been grilled | نان تُست | | w:Toast
omelette | n | eggs beaten and fried | املت | | w:Omelette
pancake | n | a thin flat cake fried in a pan | پن‌کیک | | w:Pancake
sausage | n | minced meat in a long skin | سوسیس | | w:Sausage
bacon | n | salted pork cut in thin slices | بیکن | | w:Bacon
yoghurt | n | a thick sour milk food | ماست | | w:Yogurt
porridge | n | oats cooked in milk or water | فرنی جو دوسر | | w:Porridge
burger | n | a flat round of meat in a bun | همبرگر | | w:Hamburger
pizza | n | a flat round Italian bread with toppings | پیتزا | | w:Pizza
chips | n | thin pieces of fried potato | سیب‌زمینی سرخ‌کرده | | w:French_fries
fried chicken | n | chicken cooked in hot oil | مرغ سرخ‌کرده | | w:Fried_chicken
ice cream | n | a sweet frozen food | بستنی | | w:Ice_cream
cake | n | a sweet baked food | کیک | | w:Cake
biscuit | n | a small flat dry cake | بیسکویت | | c:biscuits
chocolate | n | a sweet brown food made from cocoa | شکلات | | w:Chocolate
honey | n | a sweet food made by bees | عسل | | w:Honey
jam | n | a sweet food made from boiled fruit | مربا | | w:Fruit_preserves
tea | n | a hot drink made from leaves | چای | | c:cup of tea
coffee | n | a hot drink made from beans | قهوه | | c:cup of coffee
juice | n | a drink made from fruit | آب‌میوه | | c:orange juice glass
milk | n | a white drink from cows | شیر | | w:Milk
water | n | the clear liquid we drink | آب | | c:glass of water
menu | n | a list of dishes in a restaurant | منو | | w:Menu
tip | n | extra money given to a waiter | انعام | | c:tip restaurant
starter | n | a small dish at the start of a meal | پیش‌غذا | | w:Hors_d'oeuvre
main course | n | the biggest dish in a meal | غذای اصلی | | -
takeaway | n | food bought to eat elsewhere | غذای بیرون‌بر | | c:takeaway food
fast food | n | food that is prepared and served quickly | فست‌فود | | w:Fast_food
noodles | n | long thin pieces of pasta | رشته‌فرنگی، نودل | | w:Noodle
curry | n | a spicy dish from Asia | کاری | | w:Curry
sushi | n | Japanese rice with raw fish | سوشی | | w:Sushi
kebab | n | pieces of meat cooked on a stick | کباب | | w:Kebab
roast chicken | n | a chicken cooked in an oven | مرغ بریان | | c:roast chicken
fish and chips | n | fried fish with fried potatoes | ماهی و سیب‌زمینی سرخ‌کرده | | w:Fish_and_chips
sauce | n | a liquid served with food | سس | | w:Sauce
oil | n | a liquid fat used in cooking | روغن | | c:cooking oil bottle
vinegar | n | a sour liquid used on salads | سرکه | | w:Vinegar
mustard | n | a hot yellow sauce | خردل | | w:Mustard_(condiment)
ketchup | n | a red tomato sauce | کچاپ | | w:Ketchup
mayonnaise | n | a thick creamy white sauce | مایونز | | w:Mayonnaise
peanut | n | a small nut that grows underground | بادام‌زمینی | | w:Peanut
walnut | n | a nut with a wrinkled shell | گردو | | w:Walnut
almond | n | a flat sweet nut | بادام | | w:Almond
nut | n | a hard fruit with a kernel | آجیل، مغز | | c:mixed nuts
seed | n | a small part of a plant that grows into a new one | دانه، بذر | | c:seeds
meat | n | the flesh of animals eaten as food | گوشت | | c:raw meat
beef | n | meat from a cow | گوشت گاو | | w:Beef
pork | n | meat from a pig | گوشت خوک | | w:Pork
prawn | n | a small pink sea animal eaten as food | میگو | | w:Prawn
tuna | n | a large sea fish | ماهی تن | | w:Tuna
cheese sandwich | n | bread with cheese inside | ساندویچ پنیر | | c:cheese sandwich
pie | n | baked food with a pastry crust | پای | | w:Pie
crisps | n | thin fried slices of potato | چیپس | | w:Potato_chip
popcorn | n | maize heated until it bursts | ذرت بوداده (پاپکورن) | | w:Popcorn
sweets | n | small sugary foods | شیرینی، آب‌نبات | | c:sweets candy
candy | n | a sugary sweet | آب‌نبات | | w:Candy
lollipop | n | a sweet on a stick | آب‌نبات چوبی | | w:Lollipop
wine | n | an alcoholic drink made from grapes | شراب | | w:Wine
beer | n | an alcoholic drink made from grain | آبجو | | w:Beer
lemonade | n | a sweet lemon drink | لیموناد | | w:Lemonade
cola | n | a sweet fizzy brown drink | نوشابه‌ی کولا | | w:Cola
smoothie | n | a thick drink made of blended fruit | اسموتی | | w:Smoothie
cocktail | n | a mixed drink | کوکتل | | w:Cocktail
cafe | n | a small place serving drinks and snacks | کافه | | c:cafe
restaurant | n | a place where meals are served | رستوران | | c:restaurant interior
bar | n | a place that serves drinks | بار | | c:bar counter
pub | n | a place in Britain where people drink and talk | میخانه‌ی بریتانیایی (پاب) | | w:Pub
picnic basket | n | a basket for carrying picnic food | سبد پیک‌نیک | | c:picnic basket
barbecue | n | a meal cooked outdoors over a fire | کباب‌پز، باربیکیو | | w:Barbecue

## Sports and activities
football | n | a team game played with a round ball | فوتبال | | w:Association_football
basketball | n | a team game where you throw a ball into a hoop | بسکتبال | | w:Basketball
tennis | n | a game played with rackets and a ball over a net | تنیس | | w:Tennis
golf | n | a game played by hitting a small ball into holes | گلف | | w:Golf
volleyball | n | a team game with a ball over a high net | والیبال | | w:Volleyball
rugby | n | a team game played with an oval ball | راگبی | | w:Rugby_football
cricket | n | a bat-and-ball game played on a field | کریکت | | w:Cricket
badminton | n | a racket game played with a shuttlecock | بدمینتون | | w:Badminton
table tennis | n | a game played with small bats on a table | تنیس روی میز | | w:Table_tennis
baseball | n | an American bat-and-ball team game | بیسبال | | w:Baseball
hockey | n | a team game played with sticks and a ball or puck | هاکی | | w:Field_hockey
boxing | n | a sport in which two people fight with gloves | بوکس | | w:Boxing
wrestling | n | a sport in which two people struggle to throw each other | کشتی | | w:Wrestling
karate | n | a Japanese martial art | کاراته | | w:Karate
gymnastics | n | exercises that need strength and balance | ژیمناستیک | | w:Gymnastics
athletics | n | sports such as running and jumping | دو و میدانی | | w:Athletics_(sport)
skiing | n | sliding on snow with long boards | اسکی | | w:Skiing
skating | n | moving on ice or wheels | اسکیت | | w:Ice_skating
surfing | n | riding waves on a board | موج‌سواری | | w:Surfing
diving | n | jumping into water headfirst | شیرجه | | w:Diving_(sport)
sailing | n | travelling on water in a boat with sails | قایق‌رانی بادبانی | | w:Sailing
rowing | n | moving a boat with oars | پارو زدن | | w:Rowing
climbing | n | going up rocks or mountains | کوهنوردی، صخره‌نوردی | | w:Climbing
horse riding | n | the sport of riding horses | اسب‌سواری | | w:Equestrianism
archery | n | shooting with a bow and arrows | تیراندازی با کمان | | w:Archery
skateboarding | n | riding on a board with wheels | اسکیت‌بورد | | w:Skateboarding
weight lifting | n | lifting heavy weights as a sport | وزنه‌برداری | | w:Weightlifting
treadmill | n | a machine for running in place | تردمیل | | w:Treadmill
dumbbell | n | a short bar with weights for exercise | دمبل | | w:Dumbbell
whistle | n | a small instrument that makes a high sound | سوت | | w:Whistle
medal | n | a metal disc given as a prize | مدال | | w:Medal
finish line | n | the line that marks the end of a race | خط پایان | | c:finish line race
goalkeeper | n | the player who defends the goal | دروازه‌بان | | w:Goalkeeper
coach | n | a person who trains a sports team | مربی | | c:sports coach
team | n | a group of people playing together | تیم | | c:sports team
match | n | a game between two teams | مسابقه، بازی | | c:football match
race | n | a competition of speed | مسابقه‌ی دو | | c:running race
score | n | the number of points in a game | امتیاز | | -
champion | n | a person who wins a competition | قهرمان | | -
supporter | n | a person who backs a team | هوادار | | c:football supporters
goggles | n | tight glasses that protect the eyes | عینک شنا یا ایمنی | | w:Goggles
swimming costume | n | clothing worn for swimming | لباس شنا | | -
ski | n | a long flat board fixed to a boot for sliding on snow | اسکی (وسیله) | | c:skis
snowboard | n | a board for sliding down snow | اسنوبورد | | w:Snowboard
kayak | n | a small covered boat moved with a paddle | کایاک | | w:Kayak
parachute | n | a large cloth that slows a fall | چتر نجات | | w:Parachute
bungee jumping | n | jumping from a height with an elastic rope | بانجی جامپینگ | | w:Bungee_jumping
scuba diving | n | swimming underwater with air tanks | غواصی با کپسول | | w:Scuba_diving
yoga mat | n | a mat used for yoga | تشک یوگا | | c:yoga mat
football pitch | n | the field where football is played | زمین فوتبال | | c:football pitch
tennis court | n | the area where tennis is played | زمین تنیس | | c:tennis court
golf course | n | the land where golf is played | زمین گلف | | w:Golf_course
running track | n | a path for running races | پیست دو | | c:running track
ice rink | n | a flat area of ice for skating | پیست یخ | | w:Ice_rink
sports centre | n | a building for indoor sport | مرکز ورزشی | | c:sports centre

## Music, arts and media
guitar | n | a musical instrument with strings | گیتار | | w:Guitar
piano | n | a large keyboard instrument | پیانو | | w:Piano
violin | n | a small string instrument played with a bow | ویولن | | w:Violin
drum | n | a musical instrument you hit | طبل، درام | | c:drum kit
trumpet | n | a brass instrument you blow | ترومپت | | w:Trumpet
flute | n | a thin pipe-like instrument you blow | فلوت | | w:Flute
saxophone | n | a curved metal wind instrument | ساکسیفون | | w:Saxophone
microphone | n | a device that records or amplifies sound | میکروفون | | w:Microphone
orchestra | n | a large group of musicians | ارکستر | | w:Orchestra
choir | n | a group of singers | گروه کر | | w:Choir
band | n | a small group playing popular music | گروه موسیقی | | c:rock band concert
singer | n | a person who sings | خواننده | | c:singer on stage
painting | n | a picture made with paint | تابلو نقاشی | | c:oil painting
sculpture | n | a figure carved or made from material | مجسمه (هنر) | | w:Sculpture
gallery | n | a place where art is shown | گالری | | c:art gallery
exhibition | n | a public show of art or objects | نمایشگاه | | c:exhibition hall
canvas | n | strong cloth used for painting | بوم نقاشی | | w:Canvas
easel | n | a stand that holds a painting | سه‌پایه‌ی نقاشی | | w:Easel
pottery | n | pots and dishes made from baked clay | سفالگری | | w:Pottery
newspaper | n | a daily or weekly printed report of news | روزنامه | | w:Newspaper
magazine | n | a weekly or monthly printed publication | مجله | | w:Magazine
novel | n | a long printed story | رمان | | w:Novel
comic | n | a magazine with stories told in pictures | کمیک | | w:Comics
headline | n | the title of a newspaper article | تیتر | | w:Headline
article | n | a piece of writing in a newspaper | مقاله‌ی روزنامه | | -
advertisement | n | a public notice that promotes something | تبلیغ، آگهی | | w:Advertising
billboard | n | a large outdoor advertising board | بیلبورد | | w:Billboard
film | n | a story shown in a cinema | فیلم | | c:film reel
audience | n | the people watching a performance | تماشاگران | | w:Audience
stage | n | the raised area where actors perform | صحنه | | c:theatre stage
documentary | n | a film about real events | مستند | | -
cartoon | n | a funny drawing or animated film | کارتون | | w:Cartoon
radio station | n | a company that broadcasts radio programmes | ایستگاه رادیویی | | -
podcast | n | a digital audio programme | پادکست | | w:Podcast
album | n | a collection of songs on one disc | آلبوم موسیقی | | w:Album
song | n | a short piece of music with words | آهنگ | | -
lyrics | n | the words of a song | متن آهنگ | | -
photograph | n | a picture taken with a camera | عکس | | w:Photograph
photo album | n | a book for keeping photographs | آلبوم عکس | | c:photo album

## More places and buildings
courthouse | n | a building where legal cases are heard | دادگاه | | w:Courthouse
embassy | n | the offices of a foreign government in a country | سفارت | | w:Embassy
restaurant | n | a place where meals are served | رستوران | | c:restaurant interior
nightclub | n | a place for dancing at night | کلاب شبانه | | w:Nightclub
florist | n | a shop that sells flowers | گل‌فروشی | | c:florist shop
greengrocer | n | a shop that sells fruit and vegetables | میوه و سبزی‌فروشی | | c:greengrocer shop
chemist | n | a shop that sells medicines | داروخانه | | c:chemist shop
dry cleaner | n | a shop that cleans clothes with chemicals | خشک‌شویی | | c:dry cleaner shop
hardware shop | n | a shop that sells tools and equipment | فروشگاه ابزارآلات | | c:hardware store
department store | n | a large shop with many sections | فروشگاه بزرگ | | w:Department_store
shopping centre | n | a building with many shops | مرکز خرید | | w:Shopping_mall
souvenir shop | n | a shop selling gifts for tourists | سوغاتی‌فروشی | | c:souvenir shop
travel agency | n | a business that arranges holidays | آژانس مسافرتی | | c:travel agency
estate agency | n | a business that sells houses | بنگاه املاک | | c:estate agency
community centre | n | a place where local people meet | مرکز اجتماعی محله | | c:community centre
factory | n | a building where goods are made | کارخانه | | w:Factory
warehouse | n | a large building for storing goods | انبار | | w:Warehouse
office block | n | a large building with offices | ساختمان اداری | | c:office building
apartment block | n | a large building with many flats | مجتمع آپارتمانی | | c:apartment block
cottage | n | a small house in the countryside | کلبه | | w:Cottage
villa | n | a large house with a garden | ویلا | | w:Villa
bungalow | n | a house with only one floor | خانه‌ی یک‌طبقه | | w:Bungalow
palace | n | a large grand house of a king or queen | کاخ | | w:Palace
tower | n | a tall narrow building | برج | | w:Tower
windmill | n | a building with sails that turn in the wind | آسیاب بادی | | w:Windmill
barn | n | a farm building for storing crops | انبار مزرعه | | w:Barn
hut | n | a small simple building | کلبه‌ی ساده | | w:Hut
concert hall | n | a building for music performances | سالن کنسرت | | c:concert hall
art gallery | n | a building where art is displayed | گالری هنری | | c:art gallery
clinic | n | a place where outpatients are treated | کلینیک | | w:Clinic
health centre | n | a local medical centre | مرکز بهداشت | | c:health centre
prison | n | a place where criminals are kept | زندان | | w:Prison
port | n | a harbour for ships | بندرگاه | | w:Port
dock | n | an area of a port where ships are loaded | اسکله‌ی کشتی‌ها | | w:Dock_(maritime)
dam | n | a wall built across a river | سد | | w:Dam
car wash | n | a place where cars are cleaned | کارواش | | w:Car_wash
taxi rank | n | a place where taxis wait for passengers | ایستگاه تاکسی | | c:taxi rank
railway line | n | a track where trains run | خط آهن | | c:railway line
kerb | n | the edge of a pavement | لبه‌ی پیاده‌رو | | w:Curb
street lamp | n | a light on a pole in a street | چراغ خیابان | | c:street lamp
traffic island | n | a raised area in the middle of a road | جزیره‌ی ترافیکی | | c:traffic island

## Nature and landscape
hill | n | a raised area of land, lower than a mountain | تپه | | w:Hill
cave | n | a large hole in a hillside or under the ground | غار | | w:Cave
volcano | n | a mountain that can throw out hot lava | آتشفشان | | w:Volcano
glacier | n | a large mass of ice that moves slowly | یخچال طبیعی | | w:Glacier
iceberg | n | a large floating piece of ice | کوه یخ | | w:Iceberg
coast | n | land next to the sea | ساحل (خط ساحلی) | | w:Coast
bay | n | a curve of the shore where the sea enters | خلیج کوچک | | w:Bay
reef | n | a ridge of rock or coral under the sea | صخره‌ی مرجانی | | w:Reef
stream | n | a small narrow river | نهر | | w:Stream
canal | n | an artificial waterway | کانال | | w:Canal
meadow | n | a field of grass and flowers | چمنزار | | w:Meadow
field | n | an area of land used for crops or sport | مزرعه، زمین | | c:farm field
hedge | n | a row of bushes used as a fence | پرچین | | w:Hedge
jungle | n | a thick tropical forest | جنگل انبوه | | w:Jungle
rainforest | n | a dense forest in a hot, wet region | جنگل بارانی | | w:Rainforest
sand dune | n | a hill of sand | تپه‌ی ماسه | | w:Dune
oasis | n | a green place with water in a desert | واحه | | w:Oasis
canyon | n | a deep valley with steep sides | دره‌ی عمیق (کانیون) | | w:Canyon
plateau | n | a high flat area of land | فلات | | w:Plateau
peak | n | the pointed top of a mountain | قله | | c:mountain peak
sunrise | n | the time when the sun appears | طلوع آفتاب | | w:Sunrise
sunset | n | the time when the sun disappears | غروب آفتاب | | w:Sunset
moon | n | the object that orbits the earth | ماه | | w:Moon
star | n | a bright point in the night sky | ستاره | | c:stars night sky
planet | n | a large round object orbiting a star | سیاره | | w:Planet
sky | n | the space above the earth | آسمان | | w:Sky
horizon | n | the line where the earth seems to meet the sky | افق | | w:Horizon
shadow | n | a dark shape made when light is blocked | سایه | | w:Shadow
wave | n | a moving line of water on the sea | موج | | w:Wind_wave
tide | n | the regular rise and fall of the sea | جزر و مد | | w:Tide
shore | n | the land along the edge of the sea | کرانه | | w:Shore
pebble | n | a small smooth stone | ریگ | | w:Pebble
sand | n | tiny grains of rock on a beach | ماسه | | w:Sand
soil | n | the earth in which plants grow | خاک | | w:Soil
mud | n | wet soft earth | گل | | w:Mud
branch | n | an arm of a tree | شاخه | | c:tree branch
root | n | the part of a plant under the ground | ریشه | | c:plant roots
bush | n | a small thick plant | بوته | | w:Shrub
bud | n | a young flower not yet open | غنچه | | c:flower bud
petal | n | one of the coloured parts of a flower | گلبرگ | | w:Petal
thorn | n | a sharp point on a plant | خار | | w:Thorns,_spines,_and_prickles
rose | n | a flower with thorns and a sweet smell | گل رز | | w:Rose
tulip | n | a cup-shaped spring flower | لاله | | w:Tulip
sunflower | n | a tall plant with a large yellow flower | آفتابگردان | | w:Sunflower
daisy | n | a small white flower with a yellow centre | گل مینا | | w:Daisy
cactus | n | a desert plant with spines | کاکتوس | | w:Cactus
palm tree | n | a tropical tree with large leaves on top | نخل | | w:Arecaceae
pine tree | n | an evergreen tree with needle leaves | درخت کاج | | w:Pine
oak | n | a large tree that produces acorns | بلوط | | w:Oak
bamboo | n | a tall tropical grass with hollow stems | بامبو | | w:Bamboo
moss | n | a soft green plant growing on stones | خزه | | w:Moss
marsh | n | an area of soft wet land | مرداب | | w:Marsh
nature reserve | n | an area protected for wildlife | منطقه‌ی حفاظت‌شده | | c:nature reserve
national park | n | a large protected area of countryside | پارک ملی | | w:National_park
mountain range | n | a long line of mountains | رشته‌کوه | | w:Mountain_range
summit | n | the top of a mountain | قله، اوج | | c:mountain summit
ridge | n | a long narrow top of a hill | خط‌الرأس | | w:Ridge
gorge | n | a narrow valley with steep sides | تنگه | | w:Gorge
geyser | n | a spring that shoots hot water into the air | آبفشان | | w:Geyser
spring | n | a place where water comes out of the ground | چشمه | | c:natural spring water

## Materials and shapes
wood | n | the hard material of trees | چوب | | w:Wood
metal | n | a hard shiny material such as iron | فلز | | w:Metal
plastic | n | a light man-made material | پلاستیک | | w:Plastic
leather | n | material made from animal skin | چرم | | w:Leather
cotton | n | soft cloth made from a plant | پنبه، نخی | | w:Cotton
wool | n | soft hair from sheep used for clothes | پشم | | w:Wool
silk | n | a fine soft cloth made by silkworms | ابریشم | | w:Silk
rubber | n | an elastic material used for tyres | لاستیک (ماده) | | w:Natural_rubber
paper | n | thin material for writing on | کاغذ | | w:Paper
brick | n | a block of baked clay used for building | آجر | | w:Brick
concrete | n | a hard building material made from cement | بتن | | w:Concrete
stone | n | hard material from rock | سنگ | | w:Rock_(geology)
steel | n | a strong metal made from iron | فولاد | | w:Steel
gold | n | a valuable yellow metal | طلا | | w:Gold
silver | n | a valuable shiny white metal | نقره | | w:Silver
copper | n | a reddish-brown metal | مس | | w:Copper
fabric | n | cloth | پارچه | | w:Textile
circle | n | a round flat shape | دایره | | w:Circle
triangle | n | a shape with three sides | مثلث | | w:Triangle
rectangle | n | a shape with four sides and four right angles | مستطیل | | w:Rectangle
oval | n | a shape like an egg | بیضی | | w:Oval
cube | n | a solid shape with six equal square sides | مکعب | | w:Cube
sphere | n | a round solid shape like a ball | کره | | w:Sphere
cone | n | a solid shape with a circular base and a point | مخروط | | w:Cone

## Post, bank and services
envelope | n | a paper cover for a letter | پاکت نامه | | w:Envelope
stamp | n | a small label put on a letter before posting | تمبر | | w:Postage_stamp
courier | n | a person or company that delivers parcels | پیک | | c:courier delivery
postcode | n | letters and numbers in an address | کد پستی | | -
address | n | the details of where someone lives | آدرس | | -
bank statement | n | a record of money paid in and out | صورت‌حساب بانکی | | c:bank statement
cheque | n | a written order to a bank to pay money | چک | | w:Cheque
savings account | n | a bank account for saving money | حساب پس‌انداز | | -
mortgage | n | a loan used to buy a home | وام مسکن | | -
exchange rate | n | the price of one currency in another | نرخ تبدیل ارز | | -
letter | n | a written message sent by post | نامه | | c:letter envelope
form | n | a printed document with spaces to fill in | فرم | | c:application form
ID card | n | a card showing who you are | کارت شناسایی | | w:Identity_document
library card | n | a card that lets you borrow books | کارت کتابخانه | | c:library card
membership card | n | a card showing you belong to a club | کارت عضویت | | c:membership card
business card | n | a small card with your job details | کارت ویزیت | | w:Business_card
opening hours | n | the times when a place is open | ساعات کاری | | c:opening hours sign
notice | n | a written announcement | اطلاعیه | | c:notice
sign | n | a board giving information or a warning | تابلو | | c:sign board
leaflet | n | a small printed sheet of information | بروشور تک‌برگ | | c:leaflet
flyer | n | a printed advertisement handed out in public | پیک تبلیغاتی | | c:flyer
catalogue | n | a book listing goods for sale | کاتالوگ | | w:Catalog
coupon | n | a ticket that gives a discount | کوپن تخفیف | | w:Coupon
loyalty card | n | a card that gives points for shopping | کارت وفاداری | | c:loyalty card
gift card | n | a card with money to spend in a shop | کارت هدیه | | w:Gift_card
delivery driver | n | a person who brings goods to your home | راننده‌ی پیک | | c:delivery driver
locksmith | n | a person who makes and repairs locks | قفل‌ساز | | w:Locksmithing
laundry | n | clothes that need washing | رخت‌های کثیف؛ خشک‌شویی | | c:laundry
beauty salon | n | a place offering beauty treatments | سالن زیبایی | | c:beauty salon
optician | n | a person who tests eyes and sells glasses | عینک‌ساز، چشم‌پزشک | | c:optician

## Clothes and accessories (more)
blouse | n | a light shirt worn by women | بلوز | | w:Blouse
vest | n | a sleeveless undershirt | زیرپوش | | c:vest
cardigan | n | a knitted jacket that buttons at the front | ژاکت بافتنی | | w:Cardigan_(sweater)
hoodie | n | a sweatshirt with a hood | هودی | | w:Hoodie
shorts | n | short trousers | شلوارک | | w:Shorts
trousers | n | a garment covering both legs | شلوار | | w:Trousers
leggings | n | tight stretchy trousers | لگ | | w:Leggings
tights | n | thin tight clothing covering the legs | جوراب‌شلواری | | w:Tights
underwear | n | clothes worn next to the skin | لباس زیر | | w:Underwear
anorak | n | a warm waterproof jacket with a hood | بادگیر | | w:Anorak
overcoat | n | a long warm coat | پالتوی بلند | | w:Overcoat
waistcoat | n | a sleeveless jacket worn over a shirt | جلیقه | | w:Waistcoat
overalls | n | loose protective clothing worn over other clothes | لباس کار (اورال) | | w:Overall
cap | n | a soft flat hat with a peak | کلاه کپ | | w:Flat_cap
beanie | n | a close-fitting woollen hat | کلاه بافتنی | | w:Beanie
mittens | n | gloves without separate fingers | دستکش بی‌انگشت | | w:Mittens
flip-flops | n | open rubber shoes held on by a strap | دمپایی ساحلی | | w:Flip-flops
high heels | n | shoes with a high raised heel | کفش پاشنه‌بلند | | w:High-heeled_shoe
watch | n | a small clock worn on the wrist | ساعت مچی | | w:Watch
bracelet | n | jewellery worn around the wrist | دستبند | | w:Bracelet
earrings | n | jewellery worn on the ears | گوشواره | | w:Earring
button | n | a small round object that fastens clothes | دکمه | | w:Button
zip | n | a fastener with two rows of teeth | زیپ | | w:Zipper
pocket | n | a small bag sewn into clothes | جیب | | c:pocket jeans
sleeve | n | the part of a garment covering the arm | آستین | | w:Sleeve
collar | n | the part of a shirt round the neck | یقه | | w:Collar_(clothing)
hem | n | the folded edge of a piece of clothing | لبه‌دوزی (پایین لباس) | | -
size | n | how big or small something is | سایز | | -
fashion show | n | an event where new clothes are displayed | نمایش مد | | w:Fashion_show
washing powder | n | powder used for washing clothes | پودر لباسشویی | | c:washing powder
"""


# several data blocks belong to one topic; this keeps the topic list short and clear
RENAME = {
    "Home and furniture": "Home: rooms and furniture",
    "Kitchen items": "Home: kitchen",
    "Bathroom, bedroom and cleaning": "Home: bathroom, bedroom, cleaning",
    "Tools, garden and the house": "Home: tools, garden, house",
    "Travel and transport": "Travel: basics",
    "More travel and transport": "Travel: airport, trains, cars, hotels",
    "Animals": "Animals and plants",
    "Animals and nature": "Animals and plants",
    "Clothes and appearance": "Clothes and accessories",
    "Clothes and accessories (more)": "Clothes and accessories",
    "Hobbies, sports and leisure": "Sports and leisure",
    "Sports and activities": "Sports and leisure",
    "City and services": "City, places and buildings",
    "More places and buildings": "City, places and buildings",
    "Education and courses": "Education and university",
    "University and study": "Education and university",
    "Health and the body": "Health and medicine",
    "Food and cooking": "Food: ingredients and cooking",
    "Food and drink": "Food: meals and drinks",
}


def load_deck():
    out, seen, topic = [], set(), ""
    for line in RAW.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("##"):
            topic = RENAME.get(line[2:].strip(), line[2:].strip())
            continue
        p = [x.strip() for x in line.split("|")]
        p += [""] * (6 - len(p))
        front, pos, definition, fa, example, img = p[:6]
        if not front or not definition or front.lower() in seen:
            continue
        seen.add(front.lower())
        out.append({
            "id": "g:" + front.lower(), "kind": "word", "front": front, "pos": pos,
            "definition": definition, "synonyms": [], "antonyms": [], "fa": fa,
            "example": example, "note": "", "unit": topic, "img": img,
        })
    return out
