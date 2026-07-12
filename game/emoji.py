import streamlit as st
import random
import time

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Emoji Quest",
    page_icon="🎮",
    layout="centered"
)

# ==================================================
# BACKGROUND
# ==================================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #081b33,
        #172554,
        #312e81,
        #581c87,
        #0f766e
    );
    background-attachment: fixed;
}

.big-emoji {
    text-align: center;
    font-size: 120px;
    padding: 30px;
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# SETTINGS
# ==================================================

TOTAL_QUESTIONS = 20
TIME_LIMIT = 60

# ==================================================
# QUESTION BANK
# ==================================================

QUESTIONS = [

    {"emoji": "🦁 👑", "answer": "lion king",
     "hint": "Disney movie about a lion"},

    {"emoji": "🚢 🧊 💔", "answer": "titanic",
     "hint": "Famous ship movie"},

    {"emoji": "🕷️ 🧑", "answer": "spiderman",
     "hint": "Web-slinging superhero"},

    {"emoji": "🧙‍♂️ ⚡", "answer": "harry potter",
     "hint": "Famous young wizard"},

    {"emoji": "❄️ 👸", "answer": "frozen",
     "hint": "Animated ice queen movie"},

    {"emoji": "🐼 🥋", "answer": "kung fu panda",
     "hint": "Martial arts panda"},

    {"emoji": "🐠 🔍", "answer": "finding nemo",
     "hint": "Search for a missing fish"},

    {"emoji": "🦖 🌴", "answer": "jurassic park",
     "hint": "Famous dinosaur movie"},

    {"emoji": "🦍 👑", "answer": "king kong",
     "hint": "Giant ape movie"},

    {"emoji": "🏠 🎈", "answer": "up",
     "hint": "Flying house adventure"},

    {"emoji": "👻 🔫", "answer": "ghostbusters",
     "hint": "People who catch ghosts"},

    {"emoji": "🤖 🚗", "answer": "transformers",
     "hint": "Robots that transform"},

    {"emoji": "🦇 👨", "answer": "batman",
     "hint": "Gotham superhero"},

    {"emoji": "🐀 👨‍🍳", "answer": "ratatouille",
     "hint": "A rat who loves cooking"},

    {"emoji": "🐍 💻", "answer": "python",
     "hint": "Programming language"},

    {"emoji": "🤖 🧠", "answer": "artificial intelligence",
     "hint": "Machines that can learn"},

    {"emoji": "☁️ 💾", "answer": "cloud storage",
     "hint": "Store files online"},

    {"emoji": "🔒 🌐", "answer": "cyber security",
     "hint": "Protecting digital systems"},

    {"emoji": "🌐 💻", "answer": "internet",
     "hint": "Global computer network"},

    {"emoji": "📱 🤳", "answer": "selfie",
     "hint": "Photo of yourself"},

    {"emoji": "🍕 🇮🇹", "answer": "pizza",
     "hint": "Popular Italian food"},

    {"emoji": "🍔 🍟", "answer": "burger",
     "hint": "Popular fast food"},

    {"emoji": "🍦 ❄️", "answer": "ice cream",
     "hint": "Cold dessert"},

    {"emoji": "🐝 🍯", "answer": "honey bee",
     "hint": "Makes honey"},

    {"emoji": "🐧 ❄️", "answer": "penguin",
     "hint": "Cold-region bird"},

    {"emoji": "🐼 🎋", "answer": "panda",
     "hint": "Bamboo eater"},

    {"emoji": "🐒 🍌", "answer": "monkey",
     "hint": "Animal that loves bananas"},

    {"emoji": "🌞 🕶️", "answer": "summer",
     "hint": "Hot season"},

    {"emoji": "🌧️ ☂️", "answer": "rain",
     "hint": "Water falling from clouds"},

    {"emoji": "🌙 ⭐", "answer": "night",
     "hint": "Opposite of daytime"},

    {"emoji": "✈️ 🌍", "answer": "travel",
     "hint": "Going to different places"},

    {"emoji": "📚 🏫", "answer": "school",
     "hint": "Place to learn"},

    {"emoji": "🎓 📜", "answer": "graduation",
     "hint": "Completing your studies"},

    {"emoji": "🏖️ 🌊", "answer": "beach",
     "hint": "Sandy place near the sea"},

    {"emoji": "🎁 🎄", "answer": "christmas",
     "hint": "December celebration"},

    {"emoji": "🌈 🌧️", "answer": "rainbow",
     "hint": "Colorful arc after rain"},

    {"emoji": "🔥 🚒", "answer": "firefighter",
     "hint": "Person who fights fires"},

    {"emoji": "⚽ 🥅", "answer": "football",
     "hint": "Popular ball game"},

    {"emoji": "🎤 🎵", "answer": "singer",
     "hint": "Person who sings"},

    {"emoji": "📷 🌄", "answer": "photography",
     "hint": "Art of taking pictures"},

    {"emoji": "🚗 💨", "answer": "racing",
     "hint": "High-speed competition"},

    {"emoji": "🌞 🌻", "answer": "sunflower",
     "hint": "A yellow flower"},

    {"emoji": "⭐ 🐟", "answer": "starfish",
     "hint": "Star-shaped sea animal"},

    {"emoji": "🌙 🚶", "answer": "moonwalk",
     "hint": "Famous dance move"},

    {"emoji": "🧊 ☕", "answer": "iced coffee",
     "hint": "Cold coffee drink"},

    {"emoji": "📖 🐛", "answer": "bookworm",
     "hint": "Someone who loves reading"},

    {"emoji": "💡 🏠", "answer": "smart home",
     "hint": "Technology-enabled house"},

    {"emoji": "🛒 🌐", "answer": "online shopping",
     "hint": "Buying products on the internet"},

    {"emoji": "🎮 🕹️", "answer": "video game",
     "hint": "Digital entertainment"},

    {"emoji": "🚀 🌙", "answer": "space travel",
     "hint": "Journey beyond Earth"}
]

# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "game_started": False,
    "score": 0,
    "high_score": 0,
    "lives": 3,
    "streak": 0,
    "best_streak": 0,
    "question_number": 1,
    "current_question": None,
    "used_questions": [],
    "hint_visible": False,
    "correct_count": 0,
    "wrong_count": 0,
    "skip_count": 0,
    "golden_question": False,
    "start_time": time.time(),
    "game_complete": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==================================================
# FUNCTIONS
# ==================================================

def get_rank(score):

    if score >= 250:
        return "👑 Emoji King"

    elif score >= 150:
        return "🏆 Master"

    elif score >= 70:
        return "🔥 Pro"

    else:
        return "🌱 Beginner"


def new_question():

    available = [
        q for q in QUESTIONS
        if q["answer"] not in st.session_state.used_questions
    ]

    if not available:
        st.session_state.used_questions = []
        available = QUESTIONS.copy()

    question = random.choice(available)

    st.session_state.current_question = question

    st.session_state.used_questions.append(
        question["answer"]
    )

    # 15% chance for golden question
    st.session_state.golden_question = (
        random.random() < 0.15
    )

    st.session_state.hint_visible = False
    st.session_state.start_time = time.time()


def restart_game():

    st.session_state.score = 0
    st.session_state.lives = 3
    st.session_state.streak = 0
    st.session_state.best_streak = 0
    st.session_state.question_number = 1
    st.session_state.correct_count = 0
    st.session_state.wrong_count = 0
    st.session_state.skip_count = 0
    st.session_state.used_questions = []
    st.session_state.game_complete = False

    new_question()


def next_question():

    if st.session_state.question_number >= TOTAL_QUESTIONS:

        st.session_state.game_complete = True

    else:

        st.session_state.question_number += 1
        new_question()


# ==================================================
# HEADER
# ==================================================

st.title("🎮 EMOJI QUEST")
st.caption("✨ Created & Developed by Hepsibha ✨")

# ==================================================
# HOME PAGE
# ==================================================

if not st.session_state.game_started:

    st.divider()

    st.header("🎮 Welcome to Emoji Quest!")

    st.subheader(
        "🔥 Can you decode all the emojis?"
    )

    st.info(
        "🏁 20 Questions  •  ❤️ 3 Lives  •  ⏱️ 60 Seconds"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "🎯 Questions",
            TOTAL_QUESTIONS
        )

        st.metric(
            "❤️ Lives",
            3
        )

    with col2:

        st.metric(
            "⏱️ Time",
            "60 Sec"
        )

        st.metric(
            "🎲 Question Bank",
            len(QUESTIONS)
        )

    st.warning(
        "🌟 Golden Questions = Double Points"
    )

    st.success(
        "🔥 3 Correct Answers Continuously = Bonus Points"
    )

    st.info(
        "⏭️ Don't know the answer? Skip the question!"
    )

    st.write(
        "🌱 Beginner → 🔥 Pro → 🏆 Master → 👑 Emoji King"
    )

    if st.button(
        "🚀 START GAME",
        type="primary",
        use_container_width=True
    ):

        st.session_state.game_started = True

        restart_game()

        st.rerun()

    st.stop()

# ==================================================
# FINAL RESULT
# ==================================================

if st.session_state.game_complete:

    total_answered = (
        st.session_state.correct_count
        + st.session_state.wrong_count
    )

    if total_answered > 0:

        accuracy = round(
            st.session_state.correct_count
            / total_answered
            * 100
        )

    else:

        accuracy = 0

    st.balloons()

    st.title("🏁 CHALLENGE COMPLETE!")

    st.success(
        get_rank(st.session_state.score)
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "🏆 Final Score",
            st.session_state.score
        )

        st.metric(
            "✅ Correct",
            st.session_state.correct_count
        )

        st.metric(
            "🔥 Best Streak",
            st.session_state.best_streak
        )

    with col2:

        st.metric(
            "🥇 High Score",
            st.session_state.high_score
        )

        st.metric(
            "❌ Wrong",
            st.session_state.wrong_count
        )

        st.metric(
            "⏭️ Skipped",
            st.session_state.skip_count
        )

    st.metric(
        "🎯 Accuracy",
        f"{accuracy}%"
    )

    st.progress(
        accuracy / 100
    )

    if accuracy >= 90:

        st.success(
            "👑 Outstanding! You are an Emoji King!"
        )

    elif accuracy >= 70:

        st.success(
            "🏆 Excellent performance!"
        )

    elif accuracy >= 50:

        st.info(
            "🔥 Good game! Keep improving!"
        )

    else:

        st.warning(
            "🎮 Play again and beat your score!"
        )

    if st.button(
        "🔄 PLAY AGAIN",
        type="primary",
        use_container_width=True
    ):

        restart_game()

        st.rerun()

    if st.button(
        "🏠 HOME",
        use_container_width=True
    ):

        st.session_state.game_started = False

        st.rerun()

    st.stop()

# ==================================================
# GAME OVER
# ==================================================

if st.session_state.lives <= 0:

    st.title("💀 GAME OVER")

    st.metric(
        "🏆 Final Score",
        st.session_state.score
    )

    st.metric(
        "🥇 High Score",
        st.session_state.high_score
    )

    st.metric(
        "🔥 Best Streak",
        st.session_state.best_streak
    )

    if st.button(
        "🔄 TRY AGAIN",
        type="primary",
        use_container_width=True
    ):

        restart_game()

        st.rerun()

    if st.button(
        "🏠 HOME",
        use_container_width=True
    ):

        st.session_state.game_started = False

        st.rerun()

    st.stop()

# ==================================================
# GAME SCREEN
# ==================================================

st.success("🟢 GAME ACTIVE")

st.subheader(
    f"🏅 {get_rank(st.session_state.score)}"
)

# ==================================================
# SCOREBOARD
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "🏆 Score",
        st.session_state.score
    )

with col2:

    st.metric(
        "🥇 Best",
        st.session_state.high_score
    )

with col3:

    st.metric(
        "🔥 Streak",
        st.session_state.streak
    )

st.subheader(
    "❤️ Lives: "
    + "❤️ " * st.session_state.lives
)

# ==================================================
# TIMER
# ==================================================

elapsed = (
    time.time()
    - st.session_state.start_time
)

time_left = max(
    0,
    TIME_LIMIT - int(elapsed)
)

st.subheader(
    f"⏱️ {time_left} Seconds Left"
)

st.progress(
    time_left / TIME_LIMIT
)

if time_left <= 10:

    st.error(
        f"🚨 Hurry! Only {time_left} seconds left!"
    )

if time_left <= 0:

    st.session_state.lives -= 1

    st.session_state.wrong_count += 1

    st.session_state.streak = 0

    next_question()

    st.rerun()

# ==================================================
# QUESTION
# ==================================================

question = st.session_state.current_question

st.header(
    f"🎯 Question "
    f"{st.session_state.question_number} "
    f"of {TOTAL_QUESTIONS}"
)

st.progress(
    st.session_state.question_number
    / TOTAL_QUESTIONS
)

if st.session_state.golden_question:

    st.warning(
        "🌟 GOLDEN QUESTION 🌟"
    )

    st.success(
        "💰 Correct Answer = Double Points!"
    )

st.divider()

# BIG EMOJIS
st.markdown(
    f"""
    <div class="big-emoji">
        {question["emoji"]}
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

st.subheader(
    "🤔 What do these emojis represent?"
)

# ==================================================
# ANSWER
# ==================================================

answer = st.text_input(
    "✍️ Type Your Answer",
    placeholder="Enter your answer...",
    key=f"answer_{st.session_state.question_number}"
)

# ==================================================
# HINT
# ==================================================

if st.button(
    "💡 SHOW HINT",
    use_container_width=True
):

    st.session_state.hint_visible = True

if st.session_state.hint_visible:

    st.info(
        f"💡 {question['hint']}"
    )

# ==================================================
# SUBMIT AND SKIP
# ==================================================

col1, col2 = st.columns(2)

with col1:

    submit_button = st.button(
        "🚀 SUBMIT",
        type="primary",
        use_container_width=True
    )

with col2:

    skip_button = st.button(
        "⏭️ SKIP",
        use_container_width=True
    )

# ==================================================
# SUBMIT ANSWER
# ==================================================

if submit_button:

    user_answer = (
        answer
        .lower()
        .strip()
    )

    correct_answer = (
        question["answer"]
        .lower()
        .strip()
    )

    if not user_answer:

        st.warning(
            "⚠️ Please enter your answer!"
        )

    elif user_answer == correct_answer:

        st.session_state.streak += 1

        st.session_state.correct_count += 1

        st.session_state.best_streak = max(
            st.session_state.best_streak,
            st.session_state.streak
        )

        points = 10

        # STREAK BONUS
        if st.session_state.streak >= 3:

            points += 5

        # GOLDEN QUESTION
        if st.session_state.golden_question:

            points *= 2

        st.session_state.score += points

        # HIGH SCORE
        if (
            st.session_state.score
            > st.session_state.high_score
        ):

            st.session_state.high_score = (
                st.session_state.score
            )

        messages = [

            f"🎉 Amazing! +{points} Points!",

            f"🔥 Awesome! +{points} Points!",

            f"👑 Perfect! +{points} Points!",

            f"🚀 Superb! +{points} Points!",

            f"⭐ Brilliant! +{points} Points!"

        ]

        st.success(
            random.choice(messages)
        )

        st.balloons()

        time.sleep(1)

        next_question()

        st.rerun()

    else:

        st.session_state.lives -= 1

        st.session_state.wrong_count += 1

        st.session_state.streak = 0

        st.error(
            f"❌ Wrong Answer! "
            f"Correct Answer: "
            f"{question['answer'].title()}"
        )

        time.sleep(2)

        next_question()

        st.rerun()

# ==================================================
# SKIP QUESTION
# ==================================================

if skip_button:

    st.session_state.skip_count += 1

    st.session_state.streak = 0

    st.info(
        f"⏭️ Question skipped! "
        f"Answer: {question['answer'].title()}"
    )

    time.sleep(1)

    next_question()

    st.rerun()

# ==================================================
# LIVE STATS
# ==================================================

with st.expander(
    "📊 LIVE GAME STATS"
):

    st.write(
        f"🏆 Score: "
        f"{st.session_state.score}"
    )

    st.write(
        f"✅ Correct: "
        f"{st.session_state.correct_count}"
    )

    st.write(
        f"❌ Wrong: "
        f"{st.session_state.wrong_count}"
    )

    st.write(
        f"⏭️ Skipped: "
        f"{st.session_state.skip_count}"
    )

    st.write(
        f"🔥 Current Streak: "
        f"{st.session_state.streak}"
    )

    st.write(
        f"⭐ Best Streak: "
        f"{st.session_state.best_streak}"
    )

    st.write(
        f"🏅 Rank: "
        f"{get_rank(st.session_state.score)}"
    )

# ==================================================
# NAVIGATION
# ==================================================

st.divider()

if st.button(
    "🔄 RESTART CHALLENGE",
    use_container_width=True
):

    restart_game()

    st.rerun()

if st.button(
    "🏠 BACK TO HOME",
    use_container_width=True
):

    st.session_state.game_started = False

    st.rerun()

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "🎮 PLAY • GUESS • WIN"
)

st.caption(
    "❤️ Created & Developed by Hepsibha"
)