from main.models import Brand, Product

import random
import faker


def seed_data(num=5000):
    brands = ["Dell", "Lenovo", "Redmi", "Realme", "Samsung", "Pegion", "Tupperware", "Boat", "Butterfly", "Apple", "Sony", "LG", "Nike", "Adidas", "HP", "Asus", "Acer", "OnePlus", "Xiaomi", "Oppo", "Vivo", "Huawei", "Canon", "Nikon", "JBL", "Bose", "Philips", "Panasonic", "Whirlpool", "Godrej", "Haier", "Voltas", "Blue Star", "Carrier", "Daikin", "Hitachi", "Mitsubishi", "Toshiba", "Sharp", "TCL", "Mi", "Vu", "Thomson", "Kodak", "Motorola", "Nokia", "BlackBerry", "HTC", "Google", "Microsoft"]
    
    categories = ["Electronics", "Kitchen", "Daily Essentials", "Decorators", "Sports", "Fashion", "Home Appliances", "Books", "Toys", "Beauty", "Health", "Automotive", "Garden", "Office", "Pet Supplies", "Baby Products", "Music", "Gaming", "Travel", "Fitness"]
    
    products_by_category = {
        "Electronics": ["Laptop", "Smartphone", "Tablet", "Headphones", "Smart TV", "Gaming Console", "Wireless Mouse", "Keyboard", "Monitor", "Speaker", "Camera", "Webcam", "Router", "Power Bank", "Charger", "Cable", "Hard Drive", "SSD", "RAM", "Graphics Card", "Processor", "Motherboard", "Smartwatch", "Earbuds", "Bluetooth Speaker", "Drone", "VR Headset", "Action Camera", "Projector", "Scanner", "Printer", "Modem", "Switch", "Hub", "Adapter"],
        "Kitchen": ["Pressure Cooker", "Blender", "Microwave", "Toaster", "Coffee Maker", "Rice Cooker", "Food Processor", "Air Fryer", "Mixer Grinder", "Induction Cooktop", "Gas Stove", "Oven", "Dishwasher", "Refrigerator", "Freezer", "Juicer", "Electric Kettle", "Sandwich Maker", "Waffle Maker", "Slow Cooker", "Steamer", "Chopsticks", "Knife Set", "Cutting Board", "Cookware Set", "Bakeware", "Storage Container", "Spice Rack", "Can Opener", "Peeler"],
        "Daily Essentials": ["Shampoo", "Soap", "Toothpaste", "Face Wash", "Body Lotion", "Deodorant", "Tissue Paper", "Hand Sanitizer", "Detergent", "Dishwash Liquid", "Floor Cleaner", "Glass Cleaner", "Toilet Paper", "Paper Towels", "Laundry Detergent", "Fabric Softener", "Bleach", "Disinfectant", "Air Freshener", "Trash Bags", "Aluminum Foil", "Plastic Wrap", "Batteries", "Light Bulbs", "Candles", "Matches", "Rubber Gloves", "Sponges", "Scrub Brush", "Mop"],
        "Decorators": ["Wall Clock", "Photo Frame", "Vase", "Candle Holder", "Table Lamp", "Curtains", "Cushion Cover", "Wall Art", "Mirror", "Plant Pot", "Artificial Flowers", "Decorative Bowl", "Sculpture", "Wind Chimes", "Throw Pillow", "Area Rug", "Wall Decal", "Bookend", "Decorative Tray", "Ornament", "Figurine", "Wall Shelf", "Picture Ledge", "Tapestry", "String Lights", "Lantern", "Centerpiece", "Wreath", "Garland", "Potpourri"],
        "Sports": ["Running Shoes", "Football", "Cricket Bat", "Yoga Mat", "Dumbbells", "Tennis Racket", "Basketball", "Gym Gloves", "Water Bottle", "Track Suit", "Soccer Ball", "Baseball Bat", "Golf Club", "Hockey Stick", "Badminton Racket", "Table Tennis Paddle", "Volleyball", "Swimming Goggles", "Bicycle", "Skateboard", "Roller Skates", "Boxing Gloves", "Punching Bag", "Jump Rope", "Resistance Band", "Exercise Ball", "Treadmill", "Elliptical", "Stationary Bike", "Weight Bench"],
        "Fashion": ["T-Shirt", "Jeans", "Sneakers", "Watch", "Sunglasses", "Backpack", "Wallet", "Belt", "Cap", "Jacket", "Dress", "Skirt", "Blouse", "Sweater", "Hoodie", "Shorts", "Pants", "Leggings", "Boots", "Sandals", "Heels", "Flats", "Handbag", "Purse", "Scarf", "Gloves", "Hat", "Tie", "Suit", "Blazer"],
        "Home Appliances": ["Washing Machine", "Refrigerator", "Air Conditioner", "Vacuum Cleaner", "Water Purifier", "Ceiling Fan", "Iron", "Hair Dryer", "Electric Kettle", "Room Heater", "Air Purifier", "Humidifier", "Dehumidifier", "Space Heater", "Electric Blanket", "Sewing Machine", "Steam Cleaner", "Carpet Cleaner", "Garbage Disposal", "Water Heater", "Exhaust Fan", "Chimney", "Geyser", "Cooler", "Fan", "Light Fixture", "Chandelier", "Pendant Light", "Floor Lamp", "Desk Lamp"],
        "Books": ["Novel", "Biography", "Cookbook", "Textbook", "Dictionary", "Encyclopedia", "Comic Book", "Magazine", "Journal", "Notebook", "Planner", "Calendar", "Atlas", "Travel Guide", "Self-Help Book", "History Book", "Science Book", "Art Book", "Poetry Book", "Children's Book", "Young Adult Novel", "Mystery Novel", "Romance Novel", "Fantasy Book", "Science Fiction", "Horror Book", "Thriller", "Adventure Book", "Educational Book", "Reference Book"],
        "Toys": ["Action Figure", "Doll", "Board Game", "Puzzle", "Building Blocks", "Remote Control Car", "Stuffed Animal", "Ball", "Kite", "Yo-Yo", "Frisbee", "Jump Rope", "Hula Hoop", "Slinky", "Rubik's Cube", "Chess Set", "Checkers", "Playing Cards", "Dice", "Marbles", "Top", "Kaleidoscope", "Magic 8 Ball", "Etch A Sketch", "Play-Doh", "Crayons", "Coloring Book", "Stickers", "Craft Kit", "Model Kit"],
        "Beauty": ["Foundation", "Concealer", "Powder", "Blush", "Bronzer", "Highlighter", "Eyeshadow", "Eyeliner", "Mascara", "Lipstick", "Lip Gloss", "Nail Polish", "Perfume", "Cologne", "Face Mask", "Serum", "Moisturizer", "Cleanser", "Toner", "Exfoliator", "Sunscreen", "Primer", "Setting Spray", "Makeup Brush", "Beauty Sponge", "Tweezers", "Nail File", "Cuticle Pusher", "Hair Straightener", "Curling Iron"],
        "Health": ["Vitamins", "Supplements", "Protein Powder", "First Aid Kit", "Thermometer", "Blood Pressure Monitor", "Glucose Meter", "Pulse Oximeter", "Heating Pad", "Ice Pack", "Bandages", "Antiseptic", "Pain Reliever", "Cough Syrup", "Allergy Medicine", "Antacid", "Probiotics", "Fish Oil", "Multivitamin", "Calcium", "Iron", "Magnesium", "Zinc", "Vitamin D", "Vitamin C", "B Complex", "Omega 3", "Melatonin", "Turmeric", "Ginseng"],
        "Automotive": ["Car Battery", "Tire", "Oil Filter", "Air Filter", "Spark Plug", "Brake Pad", "Windshield Wiper", "Car Cover", "Floor Mat", "Seat Cover", "Steering Wheel Cover", "Car Charger", "GPS Navigator", "Dash Cam", "Car Vacuum", "Jump Starter", "Tool Kit", "Emergency Kit", "Car Polish", "Car Wax", "Tire Pressure Gauge", "Funnel", "Jack", "Lug Wrench", "Booster Cables", "Tow Strap", "Reflector", "Warning Triangle", "Fire Extinguisher", "Coolant"],
        "Garden": ["Seeds", "Plant", "Flower Pot", "Watering Can", "Garden Hose", "Sprinkler", "Fertilizer", "Pesticide", "Pruning Shears", "Garden Gloves", "Shovel", "Rake", "Hoe", "Trowel", "Wheelbarrow", "Compost Bin", "Mulch", "Soil", "Planter Box", "Garden Stake", "Plant Support", "Bird Feeder", "Bird Bath", "Garden Statue", "Wind Spinner", "Solar Light", "Garden Bench", "Arbor", "Trellis", "Greenhouse"],
        "Office": ["Pen", "Pencil", "Marker", "Highlighter", "Eraser", "Ruler", "Stapler", "Paper Clips", "Binder", "Folder", "Notebook", "Sticky Notes", "Calculator", "Desk Organizer", "Paper Shredder", "Laminator", "Label Maker", "Hole Punch", "Scissors", "Tape", "Glue", "Correction Fluid", "Rubber Stamp", "Ink Pad", "Business Cards", "Letterhead", "Envelope", "Mailing Labels", "File Cabinet", "Desk Chair"],
        "Pet Supplies": ["Dog Food", "Cat Food", "Pet Bed", "Collar", "Leash", "Pet Toy", "Litter Box", "Cat Litter", "Pet Carrier", "Food Bowl", "Water Bowl", "Pet Shampoo", "Pet Brush", "Nail Clippers", "Pet Gate", "Pet Crate", "Scratching Post", "Pet Treats", "Flea Spray", "Pet Vitamins", "Aquarium", "Fish Food", "Bird Cage", "Bird Seed", "Hamster Wheel", "Pet Blanket", "Pet Clothing", "ID Tag", "Waste Bags", "Training Pads"],
        "Baby Products": ["Diaper", "Baby Formula", "Baby Food", "Bottle", "Pacifier", "Bib", "Baby Clothes", "Onesie", "Baby Blanket", "Crib", "High Chair", "Stroller", "Car Seat", "Baby Monitor", "Changing Table", "Baby Bath", "Baby Lotion", "Baby Shampoo", "Baby Powder", "Rattle", "Teething Ring", "Baby Swing", "Bouncer", "Play Mat", "Baby Gate", "Night Light", "Humidifier", "Thermometer", "Baby Carrier", "Nursing Pillow"],
        "Music": ["Guitar", "Piano", "Violin", "Drums", "Flute", "Saxophone", "Trumpet", "Clarinet", "Harmonica", "Ukulele", "Bass Guitar", "Keyboard", "Microphone", "Amplifier", "Music Stand", "Metronome", "Tuner", "Guitar Pick", "Drumsticks", "Music Sheet", "CD", "Vinyl Record", "Cassette Tape", "Headphones", "Earphones", "Speaker", "Subwoofer", "Sound System", "Mixer", "Audio Interface"],
        "Gaming": ["Video Game", "Gaming Console", "Controller", "Gaming Headset", "Gaming Mouse", "Gaming Keyboard", "Gaming Chair", "Gaming Desk", "Monitor", "Graphics Card", "Gaming Laptop", "Gaming PC", "VR Headset", "Racing Wheel", "Flight Stick", "Gaming Mousepad", "Webcam", "Streaming Equipment", "Capture Card", "Gaming Microphone", "LED Lights", "Cable Management", "Cooling Fan", "Power Supply", "Memory Card", "External Hard Drive", "Gaming Backpack", "Controller Stand", "Game Storage", "Screen Protector"],
        "Travel": ["Suitcase", "Backpack", "Travel Pillow", "Eye Mask", "Ear Plugs", "Travel Adapter", "Portable Charger", "Travel Bottle", "Luggage Tag", "Passport Holder", "Travel Wallet", "Money Belt", "Travel Lock", "Packing Cubes", "Compression Socks", "Travel Towel", "First Aid Kit", "Sunscreen", "Insect Repellent", "Travel Guide", "Map", "Binoculars", "Camera", "Travel Journal", "Pen", "Notebook", "Travel Mug", "Water Bottle", "Snacks", "Travel Games"],
        "Fitness": ["Treadmill", "Exercise Bike", "Elliptical", "Rowing Machine", "Weight Bench", "Dumbbells", "Barbell", "Weight Plates", "Kettlebell", "Resistance Bands", "Pull-up Bar", "Push-up Handles", "Ab Wheel", "Medicine Ball", "Stability Ball", "Foam Roller", "Yoga Mat", "Yoga Block", "Yoga Strap", "Jump Rope", "Agility Ladder", "Cones", "Balance Board", "Suspension Trainer", "Battle Ropes", "Slam Ball", "Speed Bag", "Heavy Bag", "Boxing Gloves", "Hand Wraps"]
    }
    
    fake = faker.Faker()
    
    # Create brands if they don't exist
    brand_objects = []
    for brand_name in brands:
        brand, created = Brand.objects.get_or_create(name=brand_name)
        brand_objects.append(brand)
    
    # Create products
    for i in range(num):
        category = random.choice(categories)
        product_name = random.choice(products_by_category[category])
        brand = random.choice(brand_objects)
        
        Product.objects.create(
            name=f"{brand.name} {product_name}",
            description=fake.text(max_nb_chars=200),
            price=round(random.uniform(10.99, 999.99), 2),
            category=category,
            brand=brand
        )
    
    print(f"Successfully created {num} products!")


def update_brands():
    brands = Brand.objects.all()
    fake = faker.Faker()

    for brand in brands:
        brand.started_in = fake.date_between(start_date='-50y', end_date='today')
        brand.website = brand.name.lower().replace(" ", "") + ".com"
        brand.save()