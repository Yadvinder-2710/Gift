# ================================
# FILE: app.py
# ================================

from flask import Flask, render_template_string, request

app = Flask(__name__)

# =========================================
# LOGIN PAGE
# =========================================

login_page = '''

<!DOCTYPE html>
<html lang="en">
<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Private Login</title>

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial;
}

body{
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background:linear-gradient(135deg,#ff758c,#ff7eb3);
    overflow:hidden;
}

.login-box{
    width:350px;
    padding:40px;
    background:white;
    border-radius:20px;
    text-align:center;
    box-shadow:0 0 30px rgba(0,0,0,0.3);
    animation:fadeIn 1.5s ease;
}

.login-box h1{
    margin-bottom:20px;
    color:#ff4d6d;
}

input{
    width:100%;
    padding:14px;
    margin:10px 0;
    border:none;
    border-radius:10px;
    background:#f2f2f2;
    font-size:16px;
}

button{
    width:100%;
    padding:14px;
    border:none;
    border-radius:30px;
    background:#ff4d6d;
    color:white;
    font-size:18px;
    cursor:pointer;
    transition:0.4s;
}

button:hover{
    background:#ff1e4d;
    transform:scale(1.05);
}

.fake-text{
    margin-top:15px;
    color:gray;
    font-size:14px;
}

@keyframes fadeIn{
    from{
        opacity:0;
        transform:translateY(30px);
    }

    to{
        opacity:1;
        transform:translateY(0);
    }
}

</style>

</head>

<body>

<div class="login-box">

    <h1>Private Space ❤️</h1>

    <form action="/birthday" method="POST">

        <input type="text" name="username" placeholder="Username" required>

        <input type="password" name="password" placeholder="Password" required>

        <button type="submit">Login</button>

    </form>

    <div class="fake-text">
        Only special people can enter ✨
    </div>

</div>

</body>
</html>

'''

# =========================================
# BIRTHDAY PAGE
# =========================================

birthday_page = '''

<!DOCTYPE html>
<html lang="en">
<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Happy Birthday ❤️</title>

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial;
}

body{
    min-height:100vh;
    overflow-x:hidden;
    background:linear-gradient(135deg,#ff9a9e,#fad0c4);
    color:white;
    text-align:center;
}

/* MAIN CONTAINER */

.container{
    padding-top:50px;
    position:relative;
    z-index:10;
}

/* HEADING */

.glow{
    font-size:65px;
    animation:glow 2s infinite alternate;
}

@keyframes glow{

    from{
        text-shadow:0 0 10px white;
    }

    to{
        text-shadow:0 0 35px hotpink;
    }
}

/* CARD */

.card{
    width:80%;
    max-width:900px;
    margin:40px auto;
    background:rgba(255,255,255,0.15);
    padding:40px;
    border-radius:25px;
    backdrop-filter:blur(10px);
    box-shadow:0 0 30px rgba(255,255,255,0.2);
    animation:fadeCard 2s ease;
}

@keyframes fadeCard{

    from{
        opacity:0;
        transform:scale(0.8);
    }

    to{
        opacity:1;
        transform:scale(1);
    }
}

.card h2{
    font-size:40px;
    margin-bottom:20px;
}

.card p{
    font-size:22px;
    line-height:1.8;
    margin-bottom:30px;
}

/* PHOTO GALLERY */

.gallery{
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:20px;
}

.gallery img{
    width:250px;
    height:320px;
    object-fit:cover;
    border-radius:20px;
    transition:0.5s;
    box-shadow:0 0 20px rgba(255,255,255,0.3);
}

.gallery img:hover{
    transform:scale(1.08) rotate(2deg);
}

/* FLOATING HEARTS */

.heart{
    position:fixed;
    top:-20px;
    font-size:30px;
    animation:fall linear forwards;
}

@keyframes fall{

    to{
        transform:translateY(110vh);
    }
}

</style>

</head>

<body>

<div class="container">

    <h1 class="glow">
        Happy Birthday My Love ❤️
    </h1>

    <div class="card">

        <h2>
            Dear {{name}} ❤️
        </h2>

        <p>
            You are the most beautiful thing that ever happened in my life.
            Every moment with you feels magical.
            I hope your birthday becomes as special and beautiful as your smile.
            ❤️✨
        </p>

        <div class="gallery">

            <!-- CHANGE THESE IMAGE LINKS -->

            <img src="https://images.unsplash.com/photo-1524504388940-b1c1722653e1?q=80&w=1000">

            <img src="https://images.unsplash.com/photo-1517841905240-472988babdf9?q=80&w=1000">

            <img src="https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?q=80&w=1000">

        </div>

    </div>

</div>

<script>

/* FLOATING HEARTS */

function createHeart(){

    let heart = document.createElement("div");

    heart.classList.add("heart");

    heart.innerHTML = "❤️";

    heart.style.left = Math.random() * 100 + "vw";

    heart.style.animationDuration =
        Math.random() * 3 + 3 + "s";

    document.body.appendChild(heart);

    setTimeout(() => {
        heart.remove();
    }, 6000);
}

setInterval(createHeart, 300);

</script>

</body>
</html>

'''

# =========================================
# ROUTES
# =========================================

@app.route('/')
def login():
    return render_template_string(login_page)

@app.route('/birthday', methods=['POST'])
def birthday():

    username = request.form.get('username')

    return render_template_string(
        birthday_page,
        name=username
    )

# =========================================
# RUN
# =========================================

if __name__ == '__main__':
    app.run(debug=True)