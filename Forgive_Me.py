import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="💌 Forgive Me", page_icon="💖", layout="centered")

html_code = """
<!DOCTYPE html>
<html>
<head>
<style>
    body {
        background: linear-gradient(135deg, #ffe6f0, #fff5f8);
        font-family: 'Comic Sans MS', cursive;
        text-align: center;
        overflow: hidden;
    }

    h1 {
        color: #ff4d88;
        font-size: 42px;
        margin-top: 40px;
    }

    p {
        color: #444;
        font-size: 22px;
    }

    .btn {
        padding: 14px 28px;
        font-size: 22px;
        border: none;
        border-radius: 30px;
        cursor: pointer;
        margin: 20px;
        transition: all 0.3s ease;
    }

    #yesBtn {
        background-color: #ff4d88;
        color: white;
    }

    #noBtn {
        background-color: #ffd6e7;
        color: #ff4d88;
        position: absolute;
    }

    .heart {
        position: fixed;
        color: #ff4d88;
        animation: floatUp 3s linear infinite;
        font-size: 24px;
    }

    @keyframes floatUp {
        from {
            transform: translateY(100vh) scale(1);
            opacity: 1;
        }
        to {
            transform: translateY(-10vh) scale(2);
            opacity: 0;
        }
    }

    #message {
        display: none;
        margin-top: 30px;
        font-size: 28px;
        color: #ff4d88;
        font-weight: bold;
    }
</style>
</head>
<body>

<h1>💌 I Am Really Sorry 💌</h1>
<p>I never wanted to hurt you.</p>
<p>🥺 Would you please forgive me? 🥺</p>

<button id="yesBtn" class="btn" onclick="forgive()">💖 Yes</button>
<button id="noBtn" class="btn">🙈 No</button>

<div id="message">
    💕 Yaaay! Thank you for forgiving me 💕<br>
    You just made my heart the happiest 💖✨
</div>

<script>
const noBtn = document.getElementById("noBtn");

function moveButton() {
    const maxX = window.innerWidth - 120;
    const maxY = window.innerHeight - 80;

    const x = Math.random() * maxX;
    const y = Math.random() * maxY;

    noBtn.style.left = x + "px";
    noBtn.style.top = y + "px";
}

noBtn.addEventListener("mouseover", moveButton);
noBtn.addEventListener("touchstart", moveButton);

function forgive() {
    document.getElementById("message").style.display = "block";

    for (let i = 0; i < 40; i++) {
        let heart = document.createElement("div");
        heart.className = "heart";
        heart.innerHTML = "💖";
        heart.style.left = Math.random() * window.innerWidth + "px";
        heart.style.animationDuration = (Math.random() * 2 + 2) + "s";
        heart.style.fontSize = (Math.random() * 20 + 20) + "px";

        document.body.appendChild(heart);

        setTimeout(() => heart.remove(), 4000);
    }
}
</script>

</body>
</html>
"""

components.html(html_code, height=650, scrolling=False)