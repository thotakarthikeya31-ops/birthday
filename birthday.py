import webbrowser
import os

html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Birthday Surprise 💖</title>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@400;700&family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">

<style>
body {
    margin: 0;
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(135deg, #ffccd5, #ffe6f0, #e6f7ff, #f0e6ff);
    background-size: 400% 400%;
    animation: gradientShift 8s ease infinite;
    text-align: center;
    overflow: hidden;
    color: #333;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.page {
    display: none;
    height: 100vh;
    justify-content: center;
    align-items: center;
    flex-direction: column;
    padding: 20px;
    opacity: 0;
    transform: translateY(20px);
    transition: all 0.8s ease;
}

.active {
    display: flex;
    opacity: 1;
    transform: translateY(0);
}

/* Buttons */
button {
    padding: 15px 30px;
    border: none;
    border-radius: 30px;
    background: linear-gradient(45deg, #ff4d88, #ff6b9d);
    color: white;
    font-size: 18px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(255, 77, 136, 0.3);
    position: relative;
    overflow: hidden;
}

button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transition: left 0.5s;
}

button:hover::before {
    left: 100%;
}

button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(255, 77, 136, 0.4);
}

button:active {
    transform: translateY(0);
}

/* Countdown */
#count {
    font-size: 100px;
    color: #ff0066;
    animation: pop 1s infinite, glow 2s ease-in-out infinite alternate;
    font-weight: 700;
    text-shadow: 0 0 20px rgba(255, 0, 102, 0.5);
}

@keyframes pop {
    0% { transform: scale(1); }
    50% { transform: scale(1.2); }
    100% { transform: scale(1); }
}

@keyframes glow {
    from { text-shadow: 0 0 20px rgba(255, 0, 102, 0.5); }
    to { text-shadow: 0 0 30px rgba(255, 0, 102, 0.8), 0 0 40px rgba(255, 0, 102, 0.6); }
}

/* Hearts animation */
.hearts {
    font-size: 30px;
    animation: float 3s infinite ease-in-out;
    margin-top: 20px;
}

@keyframes float {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    25% { transform: translateY(-10px) rotate(5deg); }
    50% { transform: translateY(-20px) rotate(0deg); }
    75% { transform: translateY(-10px) rotate(-5deg); }
}

/* MEMORY SECTION */
.memory-container {
    display: flex;
    gap: 25px;
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 30px;
    max-width: 800px;
}

.memory-card {
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 15px;
    width: 200px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    transition: all 0.4s ease;
    cursor: pointer;
    border: 2px solid transparent;
    position: relative;
    overflow: hidden;
}

.memory-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,77,136,0.1), transparent);
    transition: left 0.5s;
}

.memory-card:hover::before {
    left: 100%;
}

.memory-card:hover {
    transform: translateY(-10px) scale(1.05);
    box-shadow: 0 15px 35px rgba(0,0,0,0.2);
    border-color: #ff4d88;
}

.memory-card img {
    width: 100%;
    height: 120px;
    object-fit: cover;
    border-radius: 15px;
    transition: transform 0.3s ease;
}

.memory-card:hover img {
    transform: scale(1.1);
}

.memory-card p {
    margin-top: 15px;
    font-size: 16px;
    font-weight: 500;
    color: #555;
}

/* Poem section */
.poem {
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 30px;
    max-width: 600px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    line-height: 1.8;
    font-family: 'Dancing Script', cursive;
    font-size: 24px;
    color: #333;
    animation: fadeInUp 1s ease;
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Responsive */
@media (max-width: 768px) {
    .memory-container {
        gap: 15px;
    }
    
    .memory-card {
        width: 150px;
    }
    
    #count {
        font-size: 70px;
    }
    
    .poem {
        font-size: 20px;
        padding: 20px;
    }
/* Loading dots */
.loading-dots {
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: 20px;
}

.loading-dots div {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: #ff4d88;
    margin: 0 5px;
    animation: loading 1.4s infinite ease-in-out both;
}

.loading-dots div:nth-child(1) { animation-delay: -0.32s; }
.loading-dots div:nth-child(2) { animation-delay: -0.16s; }

@keyframes loading {
    0%, 80%, 100% {
        transform: scale(0);
        opacity: 0.5;
    }
    40% {
        transform: scale(1);
        opacity: 1;
    }
}

/* Confetti */
.confetti {
    position: absolute;
    width: 10px;
    height: 10px;
    background: #ff4d88;
    animation: confetti-fall 3s linear infinite;
}

.confetti:nth-child(odd) {
    background: #ff6b9d;
    animation-duration: 2.5s;
}

.confetti:nth-child(3n) {
    background: #ffb3d9;
    animation-duration: 3.5s;
}

@keyframes confetti-fall {
    0% {
        transform: translateY(-100vh) rotate(0deg);
        opacity: 1;
    }
    100% {
        transform: translateY(100vh) rotate(720deg);
        opacity: 0;
    }
}

/* Floating particles */
.particle {
    position: absolute;
    width: 4px;
    height: 4px;
    background: rgba(255, 77, 136, 0.6);
    border-radius: 50%;
    animation: float-particle 6s infinite ease-in-out;
}

.particle:nth-child(2n) {
    animation-duration: 8s;
    animation-delay: 1s;
}

.particle:nth-child(3n) {
    animation-duration: 10s;
    animation-delay: 2s;
}

@keyframes float-particle {
    0%, 100% {
        transform: translateY(0) translateX(0) scale(1);
        opacity: 0.6;
    }
    50% {
        transform: translateY(-20px) translateX(10px) scale(1.2);
        opacity: 1;
    }
}

/* Sparkle effect */
.sparkle {
    position: absolute;
    width: 2px;
    height: 2px;
    background: #fff;
    border-radius: 50%;
    animation: sparkle 2s infinite;
}

.sparkle:nth-child(odd) {
    animation-delay: 0.5s;
}

@keyframes sparkle {
    0%, 100% { opacity: 0; transform: scale(0); }
    50% { opacity: 1; transform: scale(1); }
}

/* Typing effect */
.typing {
    overflow: hidden;
    border-right: 2px solid #ff4d88;
    white-space: nowrap;
    animation: typing 3s steps(40, end), blink-caret 0.75s step-end infinite;
}

@keyframes typing {
    from { width: 0; }
    to { width: 100%; }
}

@keyframes blink-caret {
    from, to { border-color: transparent; }
    50% { border-color: #ff4d88; }
}

/* Pulse animation */
@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.05); }
    100% { transform: scale(1); }
}

.pulse {
    animation: pulse 2s infinite;
}

/* Bounce animation */
@keyframes bounce {
    0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
    40% { transform: translateY(-10px); }
    60% { transform: translateY(-5px); }
}

.bounce {
    animation: bounce 2s infinite;
}

/* Audio controls */
.audio-controls {
    position: fixed;
    top: 20px;
    right: 20px;
    background: rgba(255, 255, 255, 0.8);
    border-radius: 50%;
    width: 50px;
    height: 50px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    transition: all 0.3s ease;
}

.audio-controls:hover {
    transform: scale(1.1);
}
</style>
</head>

<body>

<!-- Background Music -->
<audio id="bgMusic" loop preload="none">
    <!-- Audio will be loaded when needed -->
</audio>

<!-- Audio Control -->
<div class="audio-controls" onclick="toggleMusic()">
    🔊
</div>

<!-- Confetti Container -->
<div id="confetti-container"></div>

<!-- Floating Particles -->
<div id="particles-container"></div>

<!-- PAGE 1 -->
<div id="page1" class="page active">
    <div class="sparkle-container">
        <div class="sparkle"></div>
        <div class="sparkle"></div>
        <div class="sparkle"></div>
        <div class="sparkle"></div>
        <div class="sparkle"></div>
    </div>
    <h1 style="font-family: 'Dancing Script', cursive; font-size: 48px; margin-bottom: 40px;" class="typing">Tomorrow is her birthday 💖</h1>
    <button onclick="nextPage(2)" class="bounce">Start the Magic 🎁</button>
</div>

<!-- PAGE 2 -->
<div id="page2" class="page">
    <div id="count">3</div>
    <p style="font-size: 24px; margin-top: 20px; color: #ff4d88;" class="pulse">Get ready for something special...</p>
</div>

<!-- PAGE 3 -->
<div id="page3" class="page">
    <h2 style="font-family: 'Dancing Script', cursive; font-size: 36px;">Loading your surprise... 💕</h2>
    <img src="https://media.giphy.com/media/3oriO0OEd9QIDdllqo/giphy.gif" width="150" style="margin: 20px 0;">
    <div class="loading-dots">
        <div></div>
        <div></div>
        <div></div>
    </div>
</div>

<!-- PAGE 4 -->
<div id="page4" class="page">
    <h1 style="font-family: 'Dancing Script', cursive; font-size: 42px;">My girl was born today 💖</h1>
    <p style="font-size: 20px; margin: 20px 0; color: #666;">And the world became a little brighter</p>
    <button onclick="nextPage(5)">Continue the Journey 💌</button>
</div>

<!-- PAGE 5 (MESSAGE) -->
<div id="page5" class="page">
    <h1>Our Special Memories 💕</h1>

    <div class="memory-container">
        <div class="memory-card" onclick="showMemory('Our first chat 💬 - The moment we connected and everything changed forever.')">
            <img src="https://picsum.photos/200?1">
            <p>Our first chat 💬</p>
        </div>

        <div class="memory-card" onclick="showMemory('That day we laughed 😂 - Your laughter is the sweetest melody in my world.')">
            <img src="https://picsum.photos/200?2">
            <p>That day we laughed 😂</p>
        </div>

        <div class="memory-card" onclick="showMemory('Your cutest moment 😍 - When you smile, the whole world stops to admire.')">
            <img src="https://picsum.photos/200?3">
            <p>Your cutest moment 😍</p>
        </div>

        <div class="memory-card" onclick="showMemory('My favorite memory 💖 - Every moment with you is my favorite memory.')">
            <img src="https://picsum.photos/200?4">
            <p>My favorite memory 💖</p>
        </div>
    </div>

    <button onclick="nextPage(7)">Final Surprise 🎂</button>
</div>

<!-- PAGE 6 (MEMORIES) -->
<div id="page6" class="page">
    <h1>Our Special Memories 💕</h1>

    <div class="memory-container">
        <div class="memory-card" onclick="showMemory('Our first chat 💬 - The moment we connected and everything changed forever.')">
            <img src="https://picsum.photos/200?1">
            <p>Our first chat 💬</p>
        </div>

        <div class="memory-card" onclick="showMemory('That day we laughed � - Your laughter is the sweetest melody in my world.')">
            <img src="https://picsum.photos/200?2">
            <p>That day we laughed �</p>
        </div>

        <div class="memory-card" onclick="showMemory('Your cutest moment 😍 - When you smile, the whole world stops to admire.')">
            <img src="https://picsum.photos/200?3">
            <p>Your cutest moment 😍</p>
        </div>

        <div class="memory-card" onclick="showMemory('My favorite memory 💖 - Every moment with you is my favorite memory.')">
            <img src="https://picsum.photos/200?4">
            <p>My favorite memory 💖</p>
        </div>
    </div>

    <button onclick="nextPage(6)">Read Our Poem 💌</button>
</div>

<!-- PAGE 6 (POEM) -->
<div id="page6" class="page">
    <div class="poem">
        <h2 style="color: #ff4d88; margin-bottom: 20px;">A Poem for You 💖</h2>
        <p>In your eyes, I see my world so bright,<br>
        A love that grows stronger with each passing night.<br>
        Your smile, your touch, your gentle way,<br>
        Make every moment feel like a perfect day.</p>
        
        <p>Through laughter and tears, we've walked hand in hand,<br>
        Building dreams together across this vast land.<br>
        You're my sunrise, my sunset, my star,<br>
        My everything, near or far.</p>
        
        <p>Happy Birthday, my love, my heart, my soul,<br>
        With you, I've found my perfect role.<br>
        Forever yours, in joy and in grace,<br>
        My love for you, time cannot erase.</p>
    </div>
    
    <button onclick="nextPage(8)" style="margin-top: 30px;">More Precious Memories 💕</button>
</div>
<div id="page8" class="page">
    <h1 style="font-family: 'Dancing Script', cursive; font-size: 42px;">More Precious Memories 💖</h1>
    <p style="font-size: 18px; margin-bottom: 30px; color: #666;">Every moment with you is etched in my heart forever</p>

    <div class="memory-container">
        <div class="memory-card" onclick="showMemory('The way you smile 😊 - Your smile lights up my darkest days and fills my heart with joy.')">
            <img src="https://picsum.photos/200?5">
            <p>The way you smile 😊</p>
        </div>

        <div class="memory-card" onclick="showMemory('Our late-night talks 🌙 - Those conversations that made time stand still and brought us closer.')">
            <img src="https://picsum.photos/200?6">
            <p>Our late-night talks 🌙</p>
        </div>

        <div class="memory-card" onclick="showMemory('Your caring nature 💝 - How you always put others first, showing the beauty of your soul.')">
            <img src="https://picsum.photos/200?7">
            <p>Your caring nature 💝</p>
        </div>

        <div class="memory-card" onclick="showMemory('The sound of your laughter 🎶 - Music to my ears, the sweetest sound in the world.')">
            <img src="https://picsum.photos/200?8">
            <p>The sound of your laughter 🎶</p>
        </div>

        <div class="memory-card" onclick="showMemory('Your gentle touch 🤗 - A simple gesture that sends waves of love through my entire being.')">
            <img src="https://picsum.photos/200?9">
            <p>Your gentle touch 🤗</p>
        </div>

        <div class="memory-card" onclick="showMemory('Our shared dreams ✨ - Building a future together, hand in hand, heart to heart.')">
            <img src="https://picsum.photos/200?10">
            <p>Our shared dreams ✨</p>
        </div>

        <div class="memory-card" onclick="showMemory('Your inner strength 💪 - How you overcome challenges with grace and inspire me daily.')">
            <img src="https://picsum.photos/200?11">
            <p>Your inner strength 💪</p>
        </div>

        <div class="memory-card" onclick="showMemory('Forever and always ♾️ - My love for you grows stronger with each passing moment.')">
            <img src="https://picsum.photos/200?12">
            <p>Forever and always ♾️</p>
        </div>
    </div>

    <button onclick="nextPage(7)" style="margin-top: 40px;">Final Celebration 🎂</button>
</div>

<!-- PAGE 7 FINAL -->
<div id="page7" class="page">
    <h1 style="font-family: 'Dancing Script', cursive; font-size: 48px;">Happy Birthday My Love 🎂💖</h1>
    <p style="font-size: 24px; margin: 20px 0;">You are my everything 💕</p>
    <div class="hearts">❤️ 💖 💕 💞 💓 💗</div>
    <p style="font-size: 18px; margin-top: 30px; color: #666;">Click anywhere to restart the magic ✨</p>
</div>

<!-- Memory Modal -->
<div id="memory-modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); z-index: 2000; justify-content: center; align-items: center;">
    <div style="background: white; padding: 30px; border-radius: 20px; max-width: 400px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.3);">
        <h3 style="color: #ff4d88; margin-bottom: 20px;">💖 Memory 💖</h3>
        <p id="memory-text" style="font-size: 18px; line-height: 1.6;"></p>
        <button onclick="closeMemory()" style="margin-top: 20px;">Close ❤️</button>
    </div>
</div>

<script>
let current = 1;
let musicPlaying = false;
let confettiInterval;
let particleInterval;

function nextPage(page) {
    document.getElementById("page" + current).classList.remove("active");
    document.getElementById("page" + page).classList.add("active");
    current = page;

    if(page === 2) {
        startCountdown();
        createParticles();
    }
    if(page === 3) {
        setTimeout(() => nextPage(4), 4000);
    }
    if(page === 6) {
        // Poem page - no special actions needed
    }
    if(page === 8) {
        createExtraHearts();
    }
    if(page === 7) {
        startConfetti();
        playMusic();
    }
}

function startCountdown() {
    let count = 3;
    let interval = setInterval(() => {
        document.getElementById("count").innerText = count;
        count--;
        if(count < 0) {
            clearInterval(interval);
            nextPage(3);
        }
    }, 1000);
}

function toggleMusic() {
    // Music functionality disabled for now to prevent loading issues
    const control = document.querySelector('.audio-controls');
    if (musicPlaying) {
        control.innerHTML = '🔇';
    } else {
        control.innerHTML = '🔊';
    }
    musicPlaying = !musicPlaying;
    console.log('Music toggle:', musicPlaying);
}

function playMusic() {
    // Music functionality disabled for now to prevent loading issues
    // You can add a local audio file later if desired
    console.log('Music would play here');
}

function createExtraHearts() {
    const container = document.getElementById('particles-container');
    container.innerHTML = '';

    for (let i = 0; i < 15; i++) {
        const heart = document.createElement('div');
        heart.innerHTML = '💖';
        heart.style.position = 'absolute';
        heart.style.left = Math.random() * 100 + '%';
        heart.style.top = Math.random() * 100 + '%';
        heart.style.fontSize = '20px';
        heart.style.animation = 'float-particle 4s infinite ease-in-out';
        heart.style.animationDelay = Math.random() * 2 + 's';
        container.appendChild(heart);
    }
}

function startConfetti() {
    const container = document.getElementById('confetti-container');

    confettiInterval = setInterval(() => {
        for (let i = 0; i < 5; i++) {
            const confetti = document.createElement('div');
            confetti.className = 'confetti';
            confetti.style.left = Math.random() * 100 + '%';
            confetti.style.animationDelay = Math.random() * 3 + 's';
            container.appendChild(confetti);

            setTimeout(() => {
                if (confetti.parentNode) {
                    confetti.parentNode.removeChild(confetti);
                }
            }, 3000);
        }
    }, 200);
}

function showMemory(text) {
    document.getElementById('memory-text').innerText = text;
    document.getElementById('memory-modal').style.display = 'flex';
}

function closeMemory() {
    document.getElementById('memory-modal').style.display = 'none';
}

function createParticles() {
    const container = document.getElementById('particles-container');
    container.innerHTML = '';

    for (let i = 0; i < 20; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        particle.style.left = Math.random() * 100 + '%';
        particle.style.top = Math.random() * 100 + '%';
        particle.style.animationDelay = Math.random() * 6 + 's';
        container.appendChild(particle);
    }
}

function createExtraHearts() {
    const container = document.getElementById('particles-container');
    container.innerHTML = '';

    for (let i = 0; i < 15; i++) {
        const heart = document.createElement('div');
        heart.innerHTML = '💖';
        heart.style.position = 'absolute';
        heart.style.left = Math.random() * 100 + '%';
        heart.style.top = Math.random() * 100 + '%';
        heart.style.fontSize = '20px';
        heart.style.animation = 'float-particle 4s infinite ease-in-out';
        heart.style.animationDelay = Math.random() * 2 + 's';
        container.appendChild(heart);
    }
}
</script>

</body>
</html>
"""

# Save HTML file
file_path = "birthday_surprise.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

# Open in browser
webbrowser.open("file://" + os.path.abspath(file_path))