from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Pet Adoption</title>
    <style>
        body {
            margin: 0;
            height: 100vh;
            background: linear-gradient(135deg, #ff9a9e, #fad0c4);
            font-family: 'Arial';
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .container {
            text-align: center;
            color: white;
        }

        h1 {
            font-size: 4em;
            text-shadow: 2px 2px 4px #000000;
        }

        .cards {
            margin-top: 30px;
            display: flex;
            gap: 25px;
            justify-content: center;
        }

        .card {
            background: white;
            width: 200px;
            height: 230px;
            border-radius: 15px;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.3);
            padding-top: 20px;
            transition: 0.3s;
        }

        .card:hover {
            transform: scale(1.1);
        }

        .card img {
            width: 130px;
            height: 130px;
            border-radius: 15px;
        }

        .card button {
            margin-top: 10px;
            padding: 8px 20px;
            border: none;
            background: #ff7e5f;
            color: white;
            font-size: 15px;
            border-radius: 10px;
            cursor: pointer;
        }

        .card button:hover {
            background: #e0664e;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>🐾 Adopt Your New Best Friend 🐾</h1>

    <div class="cards">
       
        <div class="card">
            <img src="https://m.media-amazon.com/images/I/71YvB1o9zPL._AC_UF894,1000_QL80_.jpg">
            <h3>Dogs</h3>
            <a href="/dogs"><button>Explore</button></a>
        </div>

        <div class="card">
            <img src="https://media.tenor.com/1W-HKNvj8UoAAAAM/cat.gif">
            <h3>Cats</h3>
            <a href="/cats"><button>Explore</button></a>
        </div>

        <div class="card">
            <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT9jE8OAveTHy04XD8g37THHDLBqGGVD-kpMA&s">
            <h3>Birds</h3>
            <a href="/birds"><button>Explore</button></a>
        </div>

        <div class="card">
            <img src="https://upload.wikimedia.org/wikipedia/commons/5/5b/Oryctolagus_cuniculus_Tasmania_2_%28cropped%29.jpg">
            <h3>Rabbits</h3>
            <a href="/rabbits"><button>Explore</button></a>
        </div>

    </div>
</div>

</body>
</html>
"""

CATEGORY_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>{{name}} - Adoption</title>
    <style>
        body {
            margin: 0;
            height: 100vh;
            background: linear-gradient(135deg, #a1c4fd, #c2e9fb);
            font-family: Arial;
            display: flex;
            justify-content: center;
            align-items: center;
            color: white;
        }
        h1 {
            font-size: 4em;
        }
        a {
            margin-top: 30px;
            padding: 10px 25px;
            background: #4b79a1;
            border-radius: 10px;
            color: white;
            text-decoration: none;
        }
        a:hover {
            background: #2e4d6a;
        }
    </style>
</head>
<body>

<div>
    <h1>{{name}} Available for Adoption!</h1>
    <a href="/">⬅ Back to Home</a>
</div>

</body>
</html>
"""
DOGS_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Dogs for Adoption</title>
    <style>
        body {
            margin: 0;
            background: linear-gradient(135deg, #ffecd2, #fcb69f);
            font-family: Arial;
            color: #333;
        }

        h1 {
            text-align: center;
            padding: 30px 0;
            font-size: 3.5em;
            color: #fff;
            text-shadow: 2px 2px 4px #000;
        }

        .grid {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 25px;
            padding: 20px;
        }

        .dog-card {
            background: white;
            width: 260px;
            border-radius: 15px;
            padding: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            text-align: center;
            transition: 0.3s;
        }

        .dog-card:hover {
            transform: scale(1.08);
        }

        .dog-card img {
            width: 100%;
            height: 180px;
            border-radius: 15px;
            object-fit: cover;
        }

        .info {
            margin-top: 10px;
            font-size: 1.1em;
        }

        button {
            margin-top: 12px;
            padding: 10px 20px;
            background: #ff7e5f;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }

        button:hover {
            background: #e0664e;
        }

        .back {
            text-decoration: none;
            position: fixed;
            top: 20px;
            left: 20px;
            padding: 10px 18px;
            background: #333;
            color: white;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<a href="/" class="back">⬅ Back</a>

<h1>🐶 Dogs Available for Adoption 🐶</h1>

<div class="grid">
    {% for d in dogs %}
    <div class="dog-card">
        <img src="{{ d.img }}">
        <div class="info">
            <b>Name:</b> {{ d.name }} <br>
            <b>Breed:</b> {{ d.breed }} <br>
            <b>Age:</b> {{ d.age }} <br>
            <b>Allergies:</b> {{ d.allergies }}
        </div>
        <a href="/adopt/dog/{{ d.name }}"><button>Adopt</button></a>
    </div>
    {% endfor %}
</div>

</body>
</html>
"""
CATS_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Cats for Adoption</title>
    <style>
        body {
            margin: 0;
            background: linear-gradient(135deg, #fbc2eb, #a6c1ee);
            font-family: Arial;
            color: #333;
        }

        h1 {
            text-align: center;
            padding: 30px 0;
            font-size: 3.5em;
            color: #fff;
            text-shadow: 2px 2px 4px #000;
        }

        .grid {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 25px;
            padding: 20px;
        }

        .cat-card {
            background: white;
            width: 260px;
            border-radius: 15px;
            padding: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            text-align: center;
            transition: 0.3s;
        }

        .cat-card:hover {
            transform: scale(1.08);
        }

        .cat-card img {
            width: 100%;
            height: 180px;
            border-radius: 15px;
            object-fit: cover;
        }

        .info {
            margin-top: 10px;
            font-size: 1.1em;
        }

        button {
            margin-top: 12px;
            padding: 10px 20px;
            background: #ff7e5f;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }

        button:hover {
            background: #e0664e;
        }

        .back {
            text-decoration: none;
            position: fixed;
            top: 20px;
            left: 20px;
            padding: 10px 18px;
            background: #333;
            color: white;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<a href="/" class="back">⬅ Back</a>

<h1>🐱 Cats Available for Adoption 🐱</h1>

<div class="grid">
    {% for c in cats %}
    <div class="cat-card">
        <img src="{{ c.img }}">
        <div class="info">
            <b>Name:</b> {{ c.name }} <br>
            <b>Breed:</b> {{ c.breed }} <br>
            <b>Age:</b> {{ c.age }} <br>
            <b>Allergies:</b> {{ c.allergies }}
        </div>
        <a href="/adopt/cat/{{ c.name }}"><button>Adopt</button></a>
    </div>
    {% endfor %}
</div>

</body>
</html>
"""
BIRDS_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Birds for Adoption</title>
    <style>
        body {
            margin: 0;
            background: linear-gradient(135deg, #d4fc79, #96e6a1);
            font-family: Arial;
            color: #333;
        }

        h1 {
            text-align: center;
            padding: 30px 0;
            font-size: 3.5em;
            color: #fff;
            text-shadow: 2px 2px 4px #000;
        }

        .grid {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 25px;
            padding: 20px;
        }

        .bird-card {
            background: white;
            width: 260px;
            border-radius: 15px;
            padding: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            text-align: center;
            transition: 0.3s;
        }

        .bird-card:hover {
            transform: scale(1.08);
        }

        .bird-card img {
            width: 100%;
            height: 180px;
            border-radius: 15px;
            object-fit: cover;
        }

        .info {
            margin-top: 10px;
            font-size: 1.1em;
        }

        button {
            margin-top: 12px;
            padding: 10px 20px;
            background: #ff7e5f;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }

        button:hover {
            background: #e0664e;
        }

        .back {
            text-decoration: none;
            position: fixed;
            top: 20px;
            left: 20px;
            padding: 10px 18px;
            background: #333;
            color: white;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<a href="/" class="back">⬅ Back</a>

<h1>🐦 Birds Available for Adoption 🐦</h1>

<div class="grid">
    {% for b in birds %}
    <div class="bird-card">
        <img src="{{ b.img }}">
        <div class="info">
            <b>Name:</b> {{ b.name }} <br>
            <b>Breed:</b> {{ b.breed }} <br>
            <b>Age:</b> {{ b.age }} <br>
            <b>Allergies:</b> {{ b.allergies }} <br>
            <b>Hobby:</b> {{ b.hobby }}
        </div>
        <a href="/adopt/bird/{{ b.name }}"><button>Adopt</button></a>
    </div>
    {% endfor %}
</div>

</body>
</html>
"""
RABBITS_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Rabbits for Adoption</title>
    <style>
        body {
            margin: 0;
            background: linear-gradient(135deg, #fddb92, #d1fdff);
            font-family: Arial;
            color: #333;
        }

        h1 {
            text-align: center;
            padding: 30px 0;
            font-size: 3.5em;
            color: #fff;
            text-shadow: 2px 2px 4px #000;
        }

        .grid {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 25px;
            padding: 20px;
        }

        .rabbit-card {
            background: white;
            width: 260px;
            border-radius: 15px;
            padding: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            text-align: center;
            transition: 0.3s;
        }

        .rabbit-card:hover {
            transform: scale(1.08);
        }

        .rabbit-card img {
            width: 100%;
            height: 180px;
            border-radius: 15px;
            object-fit: cover;
        }

        .info {
            margin-top: 10px;
            font-size: 1.1em;
        }

        button {
            margin-top: 12px;
            padding: 10px 20px;
            background: #ff7e5f;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }

        button:hover {
            background: #e0664e;
        }

        .back {
            text-decoration: none;
            position: fixed;
            top: 20px;
            left: 20px;
            padding: 10px 18px;
            background: #333;
            color: white;
            border-radius: 10px;
        }
    </style>
</head>
<body>

<a href="/" class="back">⬅ Back</a>

<h1>🐰 Rabbits Available for Adoption 🐰</h1>

<div class="grid">
    {% for r in rabbits %}
    <div class="rabbit-card">
        <img src="{{ r.img }}">
        <div class="info">
            <b>Name:</b> {{ r.name }} <br>
            <b>Breed:</b> {{ r.breed }} <br>
            <b>Age:</b> {{ r.age }} <br>
            <b>Allergies:</b> {{ r.allergies }} <br>
            <b>Hobby:</b> {{ r.hobby }}
        </div>
        <a href="/adopt/rabbit/{{ r.name }}"><button>Adopt</button></a>

    </div>
    {% endfor %}
</div>

</body>
</html>
"""
RABBITS = [
    {
        "name": "Snowball",
        "breed": "Angora Rabbit",
        "age": "1 year",
        "allergies": "None",
        "hobby": "Digging",
        "img": "https://dbux0j2zzjqw9.cloudfront.net/user/19531/17179383184b.jpg"
    },
    {
        "name": "Bunny",
        "breed": "Dutch Rabbit",
        "age": "2 years",
        "allergies": "Carrots",
        "hobby": "Nibbling toys",
        "img": "https://img.hobbyfarms.com/Dutch-Rabbit-scaled.jpg"
    },
    {
        "name": "Cinnamon",
        "breed": "Lionhead Rabbit",
        "age": "8 months",
        "allergies": "Dust",
        "hobby": "Hopping around",
        "img": "https://arba.net/wp-content/uploads/2018/11/Lionhead-300x259.jpg"
    },
    {
        "name": "Poppy",
        "breed": "Mini Rex",
        "age": "1.5 years",
        "allergies": "None",
        "hobby": "Snuggling",
        "img": "https://i.redd.it/az6xny8fii8a1.jpg"
    }
]




DOGS = [
    {
        "name": "Buddy",
        "breed": "Golden Retriever",
        "age": "2 years",
        "allergies": "None",
        "img": "https://i.pinimg.com/1200x/15/c2/4c/15c24cb540965ec1a91f0a89016b7669.jpg"
    },
    {
        "name": "Max",
        "breed": "Labrador",
        "age": "3 years",
        "allergies": "Chicken",
        "img": "https://i.pinimg.com/736x/97/b3/c0/97b3c05f43f992d03e6c5cbbd9f4adad.jpg"
    },
    {
        "name": "Bella",
        "breed": "Beagle",
        "age": "1.5 years",
        "allergies": "Dust",
        "img": "https://i.pinimg.com/736x/1c/ca/9b/1cca9b08f5d4e5f9e65b915dc0d1dc7a.jpg"
    },
    {
        "name": "Rocky",
        "breed": "German Shepherd",
        "age": "4 years",
        "allergies": "None",
        "img": "https://i.pinimg.com/736x/51/e7/b8/51e7b88e9b8e987aace9a82df350a543.jpg"
    },
    {
        "name": "Coco",
        "breed": "Poodle",
        "age": "2.5 years",
        "allergies": "Wheat",
        "img": "https://i.pinimg.com/1200x/92/5c/9c/925c9cada39c0d6da561fe4426c85706.jpg"
    },
    {
        "name": "Daisy",
        "breed": "Shih Tzu",
        "age": "1 year",
        "allergies": "Milk",
        "img": "https://i.pinimg.com/736x/bb/9b/ce/bb9bcebae488db75f0b651e6dcd38f79.jpg"
    },
    {
        "name": "Charlie",
        "breed": "Husky",
        "age": "3.5 years",
        "allergies": "None",
        "img": "https://i.pinimg.com/736x/a9/b9/33/a9b933335efb2208d3c833ca9bb41c83.jpg"
    },
    {
        "name": "Luna",
        "breed": "Pug",
        "age": "2 years",
        "allergies": "Soy",
        "img": "https://i.pinimg.com/736x/0d/ad/da/0daddad75f4ca370aafee134e216fa74.jpg"
    }
]

CATS = [
    {
        "name": "Milo",
        "breed": "Persian",
        "age": "1 year",
        "allergies": "None",
        "img": "https://i.pinimg.com/1200x/c1/9a/aa/c19aaa091aeaafd1daeee4465d25f911.jpg"
    },
    {
        "name": "Lily",
        "breed": "Siamese",
        "age": "2 years",
        "allergies": "Fish",
        "img": "https://i.pinimg.com/1200x/37/ec/9b/37ec9b2909bc009921444f1c8c1ac6c0.jpg"
    },
    {
        "name": "Shadow",
        "breed": "Maine Coon",
        "age": "3 years",
        "allergies": "Dust",
        "img": "https://i.pinimg.com/1200x/27/78/d0/2778d0598ce8350639f5b6cefbd22624.jpg"
    },
    {
        "name": "Oreo",
        "breed": "Black & White Cat",
        "age": "8 months",
        "allergies": "Milk",
        "img": "https://i.pinimg.com/736x/4c/d1/b3/4cd1b37ecd9ada6f2108d0a8669e3a6e.jpg"
    }
]
BIRDS = [
    {
        "name": "Sky",
        "breed": "Parakeet",
        "age": "1 year",
        "allergies": "None",
        "hobby": "Singing loudly in the mornings",
        "img": "https://i.pinimg.com/736x/d9/f5/9e/d9f59e62f283f989a11189e278414ceb.jpg"
    },
    {
        "name": "Peach",
        "breed": "Cockatiel",
        "age": "2 years",
        "allergies": "Pollen",
        "hobby": "Dancing to music",
        "img": "https://i.pinimg.com/1200x/42/b5/0c/42b50c23749d57435c2fe6c001a03bb4.jpg"
    },
    {
        "name": "Blue",
        "breed": "Macaw",
        "age": "4 years",
        "allergies": "Dust",
        "hobby": "Mimicking human speech",
        "img": "https://i.pinimg.com/736x/7f/25/1e/7f251e12e18b1e950e30347dc89365c8.jpg"
    },
    {
        "name": "Kiwi",
        "breed": "Lovebird",
        "age": "8 months",
        "allergies": "Seeds",
        "hobby": "Playing with bells",
        "img": "https://i.pinimg.com/736x/98/d6/60/98d660127a487364343bbfc893bf5174.jpg"
    },
    {
        "name": "Ruby",
        "breed": "Sun Conure",
        "age": "1.5 years",
        "allergies": "Peanuts",
        "hobby": "Sitting on shoulders",
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTSA7VRJoi3VF-f9z9PT5EP1NyhcKnfU30yEA&s"
    },
    {
        "name": "Shadow",
        "breed": "Raven",
        "age": "3 years",
        "allergies": "None",
        "hobby": "Collecting shiny objects",
        "img": "https://cdn.britannica.com/45/125645-050-A817FE34/Common-raven.jpg"
    }
]




@app.route("/")
def home():
    return render_template_string(HOME_PAGE)

@app.route("/dogs")
def dogs():
    return render_template_string(DOGS_PAGE, dogs=DOGS)

@app.route("/cats")
def cats():
    return render_template_string(CATS_PAGE, cats=CATS)

@app.route("/birds")
def birds():
    return render_template_string(BIRDS_PAGE, birds=BIRDS)

@app.route("/rabbits")
def rabbits():
    return render_template_string(RABBITS_PAGE, rabbits=RABBITS)

@app.route("/adopt/<animal>/<name>", methods=["GET", "POST"])
def adopt(animal, name):
    if animal == "dog":
        data = DOGS
    elif animal == "cat":
        data = CATS
    elif animal == "bird":
        data = BIRDS
    elif animal == "rabbit":
        data = RABBITS
    else:
        return "Invalid animal type"

    pet = next((p for p in data if p["name"] == name), None)
    if not pet:
        return "Pet not found!"


    if request.method == "POST":
        user_name = request.form["user_name"]
        phone = request.form["phone"]
        email = request.form["email"]
        address = request.form["address"]
        members = request.form["members"]

        return redirect(url_for("confirm_adoption",
                                animal=animal,
                                name=name,
                                user_name=user_name,
                                phone=phone,
                                email=email,
                                address=address,
                                members=members))

    return f"""
    <html>
    <head>
        <title>Adoption Details</title>
        <style>
            body {{
                background: linear-gradient(135deg, #ffecd2, #fcb69f);
                font-family: Arial;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }}
            .form-box {{
                background: white;
                padding: 35px;
                border-radius: 20px;
                width: 420px;
                box-shadow: 0 4px 20px rgba(0,0,0,0.25);
            }}
            input {{
                width: 100%;
                padding: 12px;
                margin: 10px 0;
                border-radius: 8px;
                border: 1px solid #ccc;
            }}
            button {{
                width: 100%;
                padding: 12px;
                margin-top: 15px;
                background: #ff7f50;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 18px;
                cursor: pointer;
            }}
            button:hover {{
                background: #ff5722;
            }}
        </style>
    </head>
    <body>
        <div class="form-box">
            <h2>Adopt {pet['name']}</h2>
            <form method="POST">
                <input type="text" name="user_name" placeholder="Your Name" required>
                <input type="text" name="phone" placeholder="Phone Number" required>
                <input type="email" name="email" placeholder="Email ID" required>
                <input type="text" name="address" placeholder="Address" required>
                <input type="number" name="members" placeholder="No. of Family Members" required>

                <button type="submit">Submit Details</button>
            </form>
        </div>
    </body>
    </html>
    """
@app.route("/confirm")
def confirm_adoption():
    animal = request.args.get("animal")
    name = request.args.get("name")

    user_name = request.args.get("user_name")
    phone = request.args.get("phone")
    email = request.args.get("email")
    address = request.args.get("address")
    members = request.args.get("members")

    # Find correct dataset
    if animal == "dog":
        data = DOGS
    elif animal == "cat":
        data = CATS
    elif animal == "bird":
        data = BIRDS
    elif animal == "rabbit":
        data = RABBITS

    pet = next((p for p in data if p["name"] == name), None)

    return f"""
    <html>
    <head>
        <title>Adoption Successful</title>
        <style>
            body {{
                background: linear-gradient(135deg, #89f7fe, #66a6ff);
                font-family: Arial;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                color: white;
            }}
            .box {{
                background: rgba(255,255,255,0.12);
                padding: 40px;
                border-radius: 25px;
                backdrop-filter: blur(6px);
                width: 550px;
                text-align: center;
                box-shadow: 0 4px 20px rgba(0,0,0,0.3);
            }}

            .stars span {{
                font-size: 40px;
                cursor: pointer;
                color: #ddd;
            }}
            .stars span:hover,
            .stars span:hover ~ span {{
                color: gold !important;
            }}

            a {{
                margin-top: 20px;
                padding: 12px 25px;
                display: inline-block;
                background: #333;
                color: white;
                border-radius: 10px;
                text-decoration: none;
                font-size: 18px;
            }}
        </style>
    </head>

    <body>
        <div class="box">
            <h1>🎉 Adoption Successful! 🎉</h1>
            <h2>You adopted <b>{pet['name']}</b>!</h2>

            <h3>Your Details</h3>
            <p><b>Name:</b> {user_name}</p>
            <p><b>Phone:</b> {phone}</p>
            <p><b>Email:</b> {email}</p>
            <p><b>Address:</b> {address}</p>
            <p><b>Family Members:</b> {members}</p>

            <h3>Rate Your Experience ⭐</h3>
            <div class="stars">
                <span>★</span><span>★</span><span>★</span><span>★</span><span>★</span>
            </div>

            <a href="/">Go Back Home</a>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
