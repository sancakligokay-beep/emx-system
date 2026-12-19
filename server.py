import os
import random
from flask import Flask, jsonify, request, render_template_string, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "gokaysunum-secret-2026")

QUESTIONS = [
    {
        "q": "Bilgisayarın taşınmasını kolaylaştıran özellik hangisidir?",
        "o": [
            "Hafif olması",
            "Çok ağır olması",
            "Daha kalın olması",
            "Sürekli prize bağlı olması"
        ],
        "a": 0,
        "e": "Hafif bilgisayarlar çantada daha kolay taşınır."
    },
    {
        "q": "Katlanabilir ekranlı bilgisayarın önemli özelliği nedir?",
        "o": [
            "Ekranının katlanabilmesi",
            "Yemek pişirmesi",
            "Elektriksiz sonsuza kadar çalışması",
            "Kendi kendine uçması"
        ],
        "a": 0,
        "e": "Katlanabilir ekran, bilgisayarın farklı şekillerde kullanılmasını sağlar."
    },
    {
        "q": "Dizüstü bilgisayarın en büyük kolaylıklarından biri nedir?",
        "o": [
            "Kolayca taşınabilmesi",
            "Sadece masada çalışması",
            "Hiç ekranının olmaması",
            "Her zaman internetsiz olması"
        ],
        "a": 0,
        "e": "Dizüstü bilgisayarlar farklı yerlerde kullanılabilir."
    },
    {
        "q": "Bilgisayarda yazı yazmak için en çok hangi parça kullanılır?",
        "o": [
            "Klavye",
            "Hoparlör",
            "Fare altlığı",
            "Pil"
        ],
        "a": 0,
        "e": "Klavye, harfleri ve sayıları yazmamızı sağlar."
    },
    {
        "q": "Bilgisayar ekranının görevi nedir?",
        "o": [
            "Görüntüleri göstermek",
            "Bilgisayarı taşımak",
            "Elektrik üretmek",
            "Ses kaydetmek"
        ],
        "a": 0,
        "e": "Ekran, yazıları, resimleri ve videoları gösterir."
    },
    {
        "q": "Kablosuz fare kullanmanın kolaylığı nedir?",
        "o": [
            "Kabloya ihtiyaç duymaması",
            "Ekranı büyütmesi",
            "Bilgisayarı şarj etmesi",
            "Yazıcı gibi çıktı vermesi"
        ],
        "a": 0,
        "e": "Kablosuz fare, bilgisayara kablo bağlamadan kullanılabilir."
    },
    {
        "q": "Bir bilgisayarın pilinin olması ne işe yarar?",
        "o": [
            "Prizden uzakta kullanılabilmesini sağlar",
            "Ekranı temizler",
            "İnterneti hızlandırır",
            "Klavye tuşlarını değiştirir"
        ],
        "a": 0,
        "e": "Pil, bilgisayarın bir süre priz olmadan çalışmasını sağlar."
    },
    {
        "q": "Dokunmatik ekran nasıl kullanılır?",
        "o": [
            "Ekrana dokunarak",
            "Sadece uzaktan seslenerek",
            "Bilgisayarı sallayarak",
            "Fişi çekerek"
        ],
        "a": 0,
        "e": "Dokunmatik ekranda parmağımızla seçim yapabiliriz."
    },
    {
        "q": "Modüler bilgisayarda bazı parçalar için hangi kolaylık vardır?",
        "o": [
            "Kolayca değiştirilebilmeleri",
            "Hiç kullanılamamaları",
            "Her zaman yapıştırılmaları",
            "Sadece süs olmaları"
        ],
        "a": 0,
        "e": "Modüler tasarım, bazı parçaların gerektiğinde değiştirilmesini kolaylaştırır."
    },
    {
        "q": "Bilgisayarları daha hafif yapmak için hangisi tercih edilebilir?",
        "o": [
            "Hafif malzemeler kullanmak",
            "Daha fazla ağırlık eklemek",
            "Kasayı gereksiz kalınlaştırmak",
            "İçine taş koymak"
        ],
        "a": 0,
        "e": "Hafif malzemeler bilgisayarın taşınmasını kolaylaştırabilir."
    }
]

PAGE = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gökay Sunum Asistanı</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0; min-height: 100vh; padding: 20px;
    font-family: Arial, sans-serif; color: white;
    background: linear-gradient(135deg, #10152f, #253b80);
    display: flex; justify-content: center; align-items: center;
}
.panel {
    width: 100%; max-width: 760px; padding: 30px;
    background: rgba(255,255,255,.10);
    border: 1px solid rgba(255,255,255,.2);
    border-radius: 22px; box-shadow: 0 15px 50px #0005;
}
h1, .subtitle { text-align: center; }
.subtitle, .small { color: #d7defc; text-align: center; }
button {
    cursor: pointer; border: 0; border-radius: 12px;
    padding: 15px; font-size: 17px; font-weight: bold;
}
#startButton, #next, .restart {
    width: 100%; color: white; background: #344eaa; margin-top: 12px;
}
#question { font-size: 24px; margin: 25px 0; }
.option {
    display: block; width: 100%; margin: 12px 0;
    text-align: left; background: #edf1ff; color: #17234e;
}
.option:disabled { cursor: default; }
.correct { background: #36bd78 !important; color: white; }
.wrong { background: #dc5555 !important; color: white; }
#progress { height: 10px; background: #ffffff33; border-radius: 10px; overflow: hidden; }
#bar { height: 100%; width: 0; background: #42dc9b; }
#quiz, #finish { display: none; }
#feedback { min-height: 55px; line-height: 1.5; }
#next { display: none; background: #e19b35; }
</style>
</head>
<body>
<div class="panel">
    <h1>💻 Gökay Sunum Asistanı</h1>
    <p class="subtitle">Bilgisayar inovasyonları ve hafif bilgisayarlar bilgi yarışması</p>

    <section id="start">
        <h2>Hazır mısın?</h2>
        <p>Toplam 10 kolay soru var. Her soruda doğru seçeneği işaretle!</p>
        <button id="startButton" onclick="startQuiz()">🚀 Yarışmaya başla</button>
    </section>

    <section id="quiz">
        <p id="counter" class="small"></p>
        <div id="progress"><div id="bar"></div></div>
        <h2 id="question"></h2>
        <div id="options"></div>
        <p id="feedback"></p>
        <button id="next" onclick="nextQuestion()">Sonraki soru →</button>
    </section>

    <section id="finish">
        <h2>🎉 Yarışma tamamlandı!</h2>
        <h1 id="score"></h1>
        <p id="message" class="subtitle"></p>
        <button class="restart" onclick="location.reload()">Yeniden başla</button>
    </section>
</div>

<script>
let questions = [];
let index = 0;
let score = 0;
let answered = false;

async function startQuiz() {
    const response = await fetch('/questions', {method: 'POST'});
    const data = await response.json();

    if (!response.ok) {
        alert(data.error || 'Sorular yüklenemedi.');
        return;
    }

    questions = data.questions;
    index = 0;
    score = 0;
    document.getElementById('start').style.display = 'none';
    document.getElementById('quiz').style.display = 'block';
    showQuestion();
}

function showQuestion() {
    answered = false;
    const q = questions[index];
    document.getElementById('counter').textContent = `Soru ${index + 1} / 10`;
    document.getElementById('bar').style.width = `${(index / 10) * 100}%`;
    document.getElementById('question').textContent = q.q;
    document.getElementById('feedback').textContent = '';
    document.getElementById('next').style.display = 'none';

    const area = document.getElementById('options');
    area.innerHTML = '';
    q.o.forEach((option, i) => {
        const button = document.createElement('button');
        button.className = 'option';
        button.textContent = `${'ABCD'[i]}) ${option}`;
        button.onclick = () => answer(i, button);
        area.appendChild(button);
    });
}

async function answer(choice, selectedButton) {
    if (answered) return;
    answered = true;

    const response = await fetch('/answer', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({index, choice})
    });
    const result = await response.json();

    if (!response.ok) {
        document.getElementById('feedback').textContent = result.error || 'Cevap kontrol edilemedi.';
        answered = false;
        return;
    }

    const buttons = document.querySelectorAll('.option');
    buttons.forEach(button => button.disabled = true);
    buttons[result.correctIndex].classList.add('correct');

    if (result.correct) {
        score++;
        document.getElementById('feedback').textContent = '✅ Doğru! ' + result.explanation;
    } else {
        selectedButton.classList.add('wrong');
        document.getElementById('feedback').textContent = '❌ Yanlış. ' + result.explanation;
    }
    document.getElementById('next').style.display = 'block';
}

function nextQuestion() {
    index++;
    if (index >= questions.length) {
        document.getElementById('quiz').style.display = 'none';
        document.getElementById('finish').style.display = 'block';
        document.getElementById('score').textContent = `${score} / 10`;
        document.getElementById('message').textContent =
            score === 10 ? 'Mükemmel! Beş sorunun tamamını bildin!' : 'Güzel çalışma! Yeni bilgiler öğrenmeye devam!';
        return;
    }
    showQuestion();
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)


@app.route("/questions", methods=["POST"])
def get_questions():
    selected = QUESTIONS.copy()
    random.shuffle(selected)

    quiz = []
    for question in selected:
        options = question["o"].copy()
        correct_text = options[question["a"]]
        random.shuffle(options)
        quiz.append({
            "q": question["q"],
            "o": options,
            "answer": options.index(correct_text),
            "explanation": question["e"]
        })

    session["quiz"] = quiz
    return jsonify({"questions": [{"q": q["q"], "o": q["o"]} for q in quiz]})


@app.route("/answer", methods=["POST"])
def check_answer():
    data = request.get_json(silent=True) or {}

    try:
        index = int(data.get("index", -1))
        choice = int(data.get("choice", -1))
    except (TypeError, ValueError):
        return jsonify({"error": "Geçersiz cevap."}), 400

    quiz = session.get("quiz", [])
    if not 0 <= index < len(quiz) or not 0 <= choice < 4:
        return jsonify({"error": "Cevap bilgisi geçersiz."}), 400

    question = quiz[index]
    correct = choice == question["answer"]
    return jsonify({
        "correct": correct,
        "correctIndex": question["answer"],
        "explanation": question["explanation"]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
