import streamlit as st
import datetime

# -----------------------
# ❄️ DEVELOPMENT MODE (for testing before Dec 1)
# -----------------------
DEV_MODE = False     # set to False in December
DEV_DAY = 24         # choose a day to preview (1–25)


# -----------------------
# CONFIGURATION
# -----------------------
st.set_page_config(page_title="Cutie Advent Calendar", page_icon="🎄", layout="centered")

# -----------------------
# 🎶 SONG DATA
# -----------------------
songs = {
    1: {"title": "Bless the Telephone", "url": "https://open.spotify.com/track/0620OecAlwJQxWieRW4L9s", "msg": "Happy December my snow angel! Since I can't get you a chocolate advent calendar this year, I've instead tried to be creative. So, for each day until Christmas, I have decided to dedicate one song a day that reminds me of you! I want you to listen to the song (preferably more than once) and think about me hihi. Today's song is about how a call from you makes everything better. The long distance has been hard, but bless the telephone."},
    2: {"title": "I Can Buy You", "url": "https://open.spotify.com/track/63Q2whR0MNIKhjBB95yXsG", "msg": "This is a song I listened to a lot the summer we met. I have a very strong memory of listening to this song on repeat on a bus from Nice to St Tropez, going to Olivia's house. To me, the song was about how badly I wanted you to like me as much as I liked you. It was a really scary feeling. I remember thinking that I'd spend all my money on you if only I had any, just to impress you!"},
    3: {"title": "Jackie & Wilson", "url": "https://open.spotify.com/track/3pddBDTjIsGkyaYHxLnJqo", "msg": "Happy Wednesday my tootie! This song always makes me thinks what we would like be as parents: we'll name our children Jackie and Wilson, raise 'em on rhythm and blues."},
    4: {"title": "7 Days", "url": "https://open.spotify.com/track/0gPQTLaqHDgdupKEok7J2x", "msg": "THIS IS OUR SONG!!!!"},
    5: {"title": "The Distance", "url": "https://open.spotify.com/track/1d3RMBeBUq9frA2GRJRUA0", "msg": "I remember playing this song in London Fields on a sunny day with you and Soph. We were so shy with each other and I remember you liking the song, which made me relieved cause I know my music taste can be a bit... unique. That's why I always think of you when I hear this song. "},
    6: {"title": "Baby Britain", "url": "https://open.spotify.com/track/3pwj90XGAD6I0jO3q6fkCx", "msg": "I know this song has some sad lyrics and political commentary, but every time I hear it, I can’t help thinking of my Baby Britain cutie. You’re so beautiful that even if you were only half as smart, you’d still be a “work of art“."},
    7: {"title": "December, 1963 (Oh What A Night!)", "url": "https://open.spotify.com/track/1hQFF33xi8ruavZNyovtUN", "msg": "This song makes me think of dancing with tootie at home, at a wedding, or in a Lisbon air bnb! So many cutie memories, all timeless, just like a night in December 1963!"},
    8: {"title": "Tennessee Orange", "url": "https://open.spotify.com/track/6DLbBlGIOjjEj0dNN25zhZ", "msg": "Today you get the first cheesy country song of the calendar! This song is about finding a new team to root for instead of your home country. I'll proudly wear English red (even though I look better in blue and yellow), because to me, you are home."},
    9: {"title": "Under Attack", "url": "https://open.spotify.com/track/3MsQJQPi172pXgXcYGlenx", "msg": "Cutie we can't have 25 songs without ABBA! I used to listen to this song when we first met, relating to how scary it felt to fall in love with you. I was truly under attack by your cuteness!"},
    10: {"title": "Crimson & Clover", "url": "https://open.spotify.com/track/0I4yYE831a8SW8QIx6bz4x", "msg": "I listened to this song a lot the summer I lived in Cambridge, which now feels like we barely knew each other back then! It’s such a romantic song, and it always makes me think of those train rides back to London just to see you."},
    11: {"title": "Château Lobby #4", "url": "https://open.spotify.com/track/6USyISjCzylIdwlnOpdFNQ", "msg": "To me, this is the ultimate love song. The lyrics “people are boring, but you're something else I can't explain, here take my last name” always make me think of us. I never thought I'd meet someone who I didn't get bored of, and I think you felt the same. Every line of this song reminds me of my loml <3."},
    12: {"title": "Cowboy Take Me Away", "url": "https://open.spotify.com/track/3rXCZRMiMZp0feGcYXpwYX", "msg": "Another country song today because you're my cowboy cutie!"},
    13: {"title": "Waterloo", "url": "https://open.spotify.com/track/3Dy4REq8O09IlgiwuHQ3sk", "msg": "This song makes me think of you for obvious reasons: first, because you're my little British tootie, and second, because just like ABBA in this song, I felt like I was defeated by love the moment I met you."},
    14: {"title": "Something Like That", "url": "https://open.spotify.com/track/6leiB1fEsTnVCuPiielde5", "msg": "It's day 14!!! EEEKKkkkk!! To celebrate I'm giving you a happy song to listen to today! I can't be having a cutie song calendar without including a song from Tim McGraw! I know I don't remember our first kiss, but our second kiss I remember very well - a heart don't forget something like that!"},
    15: {"title": "Sweet Nothing", "url": "https://open.spotify.com/track/0wavGRldH0AWyu2zvTz8zb", "msg": "Of course we need some TayTay in this calendar as well! Many of her songs make me think of you, but this one in particular. When the world feels scary and I get overwhelmed with all the pressures of life, I love that I can come home to you and feel safe and comforted by your love. You never ask for anything more than just me being me, and that means the world to me."},
    16: {"title": "Here, There and Everywhere", "url": "https://open.spotify.com/track/47gNXRKcBJxu6bOvmyUroI", "msg": "No matter where I am in the world, I know I'll have a good life as long as you're here, there and everywhere with me."},
    17: {"title": "Knock You Down", "url": "https://open.spotify.com/track/3OWcWJz1c0pIc6L3IDDhpP", "msg": "I KNOW Kanye is a bit controversial, but this song makes me nostalgic for when we first started dating and I didn't expect to fall in love, but I just couldn't help it! I used to be so independent and now I'm thinking about our future and being with you for the rest of my life! You totally knocked me down, cutie."},
    18: {"title": "Invisible String", "url": "https://open.spotify.com/track/6VsvKPJ4xjVNKpI8VVZ3SV", "msg": "This song is based on an East Asian folk tale about an invisible red string that connects soulmates, no matter time, place, or circumstance. I love thinking about all the times we potentially were in the same place but didn't meet yet, and how all the little decisions in our lives led us to eventually both be at Bread and Butter that day we first met. It's nice to think that there was an invisible string tying you to me."},
    19: {"title": "Break Up In A Small Town", "url": "https://open.spotify.com/track/7aftSOGSOpSoIlVAQVBb71", "msg": "This is tootie's favorite song and he deserves to have it in his advent calendar! I want you to put this on full volume and sing along at the top of your lungs, my cutie pie!"},
    20: {"title": "You Should Probably Leave", "url": "https://open.spotify.com/track/2UikqkwBv7aIvlixeVXHWt", "msg": "I used to listen to this song cycling back from Unit 3 to the Bungalow, thinking about how it is probably best to leave now because if I just did what I wanted, I'd stay forever and that would be way too intense! But I never want to leave you cutie, and now I don't have to hide it anymore <3. "},
    21: {"title": "Cowboy Like Me", "url": "https://open.spotify.com/track/52OkpDsU6MmPx1AwGOb6Ap?si=efb595eab4ca4bd6", "msg": "This song may technically be about two con men falling in love—but it always makes me think of us. When we met, we were really just looking out for ourselves, like two cowboys, strong-willed and independent, convinced we’d never be tied down. Yet, we ended up falling in love by accident—something you don’t even realise is happening until you’re already in it completely (“forever is the sweetest con”). In that way, I like to think of us as two con artists who somehow found a forever love, despite being naturally unromantic and a little cynical hihi."},
    22: {"title": "Run", "url": "https://open.spotify.com/track/1EXMjx4nCIvYTaY5CZMUSl", "msg": "Today's song is one of the first country songs I ever listened to! I have been coming back to this song again since moving to Amsterdam, since it really "},
    23: {"title": "So Hot You're Hurting My Feelings", "url": "https://open.spotify.com/track/5B6Kjha6RRIMWGN7zGsAaT", "msg": "I used to listen to this song when we first started dating because you're really so hot it hurt my feelings! I remember all my friends saying that you were the first guy they'd seen me date who might actually be out of my league (or at least on the same level hihi). Even now, after almost 4 years (!!), I still look at you sometimes and get annoyed at how painfully perfect your face is. It's really incredible! I've also been listening to this song during the long-distance, beacuse every time you send me a photo of yourself, it truly does make my heart ache beacuse of how beautiful you are. In that way, I like to think of us as two con artists who found a forever love in a lawless, hopeless place."},
    24: {"title": "PoP! Goes My Heart", "url": "https://open.spotify.com/track/6uKWa5NMmmgptSs2xC0cuo", "msg": "MERRY CHRISTMAS EVE CUTIE!!! This song is from one of my all time favourite Christmas films, which I don't think we've watched together yet - Music and Lyrics! It's with Hugh Grant (ofc hihi) and this is an original song from the film. Look up the music video and enjoy the cheesy vibes! My heart goes PoP for you my angel! I love you so much - GOD JUL!"},    
}


# -----------------------
# 📅 DATE LOGIC
# -----------------------
if DEV_MODE:
    today = DEV_DAY
else:
    today = datetime.date.today().day

max_day = 25


# -----------------------
# 🎄 TITLE
# -----------------------
st.markdown('<h1 class="title">🎄 Cutie Advent Calendar 🎄</h1>', unsafe_allow_html=True)


# -----------------------
# SHOW SONG OF THE DAY
# -----------------------
if 1 <= today <= max_day:
    if songs.get(today) and songs[today]["title"]:
        st.markdown(f'<h2 class="day-number">🧑‍🎄 Day {today} 🧑‍🎄</h2>', unsafe_allow_html=True)
        st.markdown('<div class="day-box">', unsafe_allow_html=True)

        # Song line with "Song:" text in cranberry red
        st.markdown(
            f'<p class="song-title">Song: <a href="{songs[today]["url"]}" target="_blank">{songs[today]["title"]}</a></p>',
            unsafe_allow_html=True
        )
        
        # Message text
        st.markdown(f'<p class="song-msg">{songs[today]["msg"]}</p>', unsafe_allow_html=True)

        # Embed Spotify track
        embed_url = songs[today]['url'].replace("open.spotify.com/track", "open.spotify.com/embed/track")
        st.components.v1.iframe(embed_url, height=85)

        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown(
            '<p style="color:black; font-weight:bold;">Today\'s song hasn\'t been added yet 🎁</p>',
            unsafe_allow_html=True
        )
else:
    st.write("Future days are hidden… 🎅")

# -----------------------
# 🎅 DAYS UNTIL CHRISTMAS
# -----------------------
christmas = datetime.date(datetime.date.today().year, 12, 24)
today_real = datetime.date.today()
days_left = (christmas - today_real).days

if days_left >= 0:
    st.markdown(f'<h2 class="countdown"> ❄️ {days_left} days until Christmas ❄️ </h2>',
                unsafe_allow_html=True)
    
# -----------------------
# CUSTOM STYLE + SNOW + SANTA
# -----------------------
st.markdown(
"""
<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Pacifico&family=Caveat&display=swap" rel="stylesheet">

<style>
/* Apply background and font to Streamlit container */
.stApp {
    background-color: #f7efe3 !important; /* warm cream */
    font-family: 'Caveat', cursive !important;
}

/* Title */
h1.title {
    text-align: center;
    font-size: 55px;
    color: #b22222; /* cranberry red */
    font-weight: bold;
    margin-bottom: 0.2em;
    text-shadow: 0.5px 0.5px 0 #fff6;
    font-family: 'Pacifico', cursive;
}

/* Countdown */
h2.countdown {
    text-align: center;
    font-size: 30px;
    color: #2e6b3b; /* forest green */
    margin-top: -10px;
    margin-bottom: 25px;
    font-weight: bold;
    font-family: 'Caveat', cursive;
}

/* Day number */
h2.day-number {
    color: #d2691e; /* chocolatey orange */
    font-family: 'Georgia', serif;
}

/* Song title including the "Song:" text */
.song-title {
    color: #b22222; /* cranberry red */
    font-weight: bold;
    font-family: 'Pacifico', cursive;
}
.song-title a {
    color: #d2691e; /* chocolatey orange */
    font-family: 'Georgia', serif;
}

/* Message text */
.song-msg {
    color: #4b3832; /* warm brown */
    font-size: 18px;
    line-height: 1.5;
    font-family: 'Georgia', serif;
}

/* Snowflakes */
.snowflake {
    position: fixed;
    top: -2em;
    font-size: 1.6em;
    color: white;
    user-select: none;
    animation-name: fall;
    animation-iteration-count: infinite;
    pointer-events: none;
    z-index: 9999;
}

@keyframes fall {
    0% { transform: translateY(-2em) translateX(0); }
    100% { transform: translateY(110vh) translateX(50px); }
}

/* Snowflake timings */
.snowflake:nth-child(1) { left: 10%; animation-duration: 6s; animation-delay: 0s; }
.snowflake:nth-child(2) { left: 20%; animation-duration: 8s; animation-delay: 2s; }
.snowflake:nth-child(3) { left: 30%; animation-duration: 7s; animation-delay: 1s; }
.snowflake:nth-child(4) { left: 40%; animation-duration: 9s; animation-delay: 3s; }
.snowflake:nth-child(5) { left: 50%; animation-duration: 6.5s; animation-delay: 1.5s; }
.snowflake:nth-child(6) { left: 60%; animation-duration: 7.5s; animation-delay: 0.5s; }
.snowflake:nth-child(7) { left: 70%; animation-duration: 8.5s; animation-delay: 2.5s; }
.snowflake:nth-child(8) { left: 80%; animation-duration: 9.5s; animation-delay: 3.5s; }
.snowflake:nth-child(9) { left: 90%; animation-duration: 10s; animation-delay: 1s; }

/* Santa walking */
#santa {
    position: fixed;
    bottom: 10px;
    left: -200px;
    font-size: 70px;
    z-index: 9998;
    animation: santa-walk 20s linear infinite;
}
@keyframes santa-walk {
    0% { left: -200px; }
    100% { left: 120%; }
}
</style>

<!-- Snowflakes -->
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>
<div class="snowflake">❄️</div>

<!-- Santa -->
<div id="santa">🎅</div>
""",
unsafe_allow_html=True
)