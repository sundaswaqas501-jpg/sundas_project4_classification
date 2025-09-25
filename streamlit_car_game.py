import streamlit as st

st.set_page_config(page_title="sundas_car_game", layout="centered")

GAME_HTML = r"""
<!doctype html>
<html>
<head>
    <title>sundas_car_game</title>
    <style>
        body { margin:0; background:#111; display:flex; flex-direction:column; align-items:center; }
        canvas { background:#333; display:block; margin:auto; border:2px solid #555; outline:none; }
        #jumpBtn, #startBtn {
            margin-top: 10px;
            padding: 12px 30px;
            font-size: 20px;
            background: #28a745;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }
        #jumpBtn:active, #startBtn:active {
            background: #218838;
        }
    </style>
</head>
<body>
    <canvas id="gameCanvas" width="600" height="400" tabindex="1"></canvas>
    <button id="startBtn">START 🚦</button>
    <button id="jumpBtn">JUMP 🚀</button>

<script>
    const canvas = document.getElementById("gameCanvas");
    const ctx = canvas.getContext("2d");

    const carImg = new Image();
    carImg.src = "https://i.ibb.co/3C6W4RY/green-car.png";

    const bombImg = new Image();
    bombImg.src = "https://i.ibb.co/DVtM6sM/bomb.png";

    const tankImg = new Image();
    tankImg.src = "https://i.ibb.co/6Y6dQ3k/tank.png";

    let car = { x: 70, y: 300, w: 70, h: 40, dy: 0 };
    let obstacles = [];
    let frame = 0;
    let score = 0;
    let gameOver = true;
    let gameSpeed = 3;
    let jumpRequested = false;

    function resetGame(){
        car.y = 300;
        car.dy = 0;
        obstacles = [];
        frame = 0;
        score = 0;
        gameOver = false;
        loop();
    }

    function triggerJump(){
        if(car.y >= 300 && !jumpRequested){
            jumpRequested = true;
        }
    }

    function drawCar(){
        if(carImg.complete){
            ctx.drawImage(carImg, car.x, car.y, car.w, car.h);
        }
    }

    function drawObstacles(){
        obstacles.forEach(o => {
            let img = o.type === "tank" ? tankImg : bombImg;
            if(img.complete){
                ctx.drawImage(img, o.x, o.y, o.w, o.h);
            }
        });
    }

    function updateObstacles(){
        obstacles.forEach(o => { o.x -= gameSpeed; });
        if(frame % 120 === 0){
            let isBoss = (score >= 30 && Math.random() < 0.2);
            if(isBoss){
                obstacles.push({x:600, y:335, w:30, h:20, type:"tank"}); // tank size chhota
            } else {
                obstacles.push({x:600, y:335, w:15, h:15, type:"bomb"}); // bomb size chhota
            }
        }
        obstacles = obstacles.filter(o => o.x + o.w > 0);
    }

    function checkCollision(){
        for(let o of obstacles){
            if(car.x < o.x + o.w && car.x + car.w > o.x &&
               car.y < o.y + o.h && car.y + car.h > o.y){
               gameOver = true;
            }
        }
    }

    function drawScore(){
        ctx.fillStyle = "white";
        ctx.font = "20px Arial";
        ctx.fillText("Score: " + score, 10, 30);
    }

    function updateCar(){
        if(jumpRequested && car.y >= 300){
            car.dy = -15;
            jumpRequested = false;
        }
        car.y += car.dy;
        car.dy += 0.7;
        if(car.y >= 300){
            car.y = 300;
            car.dy = 0;
        }
    }

    function loop(){
        if(gameOver) return;
        ctx.clearRect(0,0,600,400);
        drawCar();
        drawObstacles();
        drawScore();
        updateCar();
        updateObstacles();
        checkCollision();
        if(frame % 50 === 0) score++;
        frame++;
        requestAnimationFrame(loop);
    }

    document.getElementById("startBtn").addEventListener("click", resetGame);
    document.getElementById("jumpBtn").addEventListener("click", triggerJump);
    document.addEventListener("keydown", e => {
        if(e.code === "Space" || e.code === "ArrowUp"){ triggerJump(); }
    });
    canvas.addEventListener("touchstart", e => { triggerJump(); e.preventDefault(); });
</script>
</body>
</html>
"""

st.title("🚗 sundas_car_game")
st.components.v1.html(GAME_HTML, height=600)