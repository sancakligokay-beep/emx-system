
import os
import random
from flask import Flask, jsonify, request, render_template_string, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "gokaysunum-secret-2026")

QUESTIONS = {
    "kolay": [
        {
            "q": "Bilgisayarın beyni olarak bilinen parça hangisidir?",
            "o": ["RAM", "CPU", "SSD", "GPU"],
            "a": 1,
            "e": "CPU komutları işler ve işlemleri yönetir."
        },
        {
            "q": "RAM nasıl bir bellektir?",
            "o": ["Kalıcı", "Manyetik", "Geçici", "Optik"],
            "a": 2,
            "e": "RAM, bilgisayar kapandığında içindeki verileri kaybeder."
        },
        {
            "q": "HDD verileri hangi teknolojiyle saklar?",
            "o": ["Manyetik disk", "Lazer", "RAM yongası", "Ses dalgası"],
            "a": 0,
            "e": "HDD, verileri manyetik plakalar üzerinde saklar."
        },
        {
            "q": "SSD'nin temel görevi nedir?",
            "o": ["Ses üretmek", "Görüntü göstermek", "İşlem yapmak", "Veri depolamak"],
            "a": 3,
            "e": "SSD, verileri flash bellek yongalarında saklar."
        },
        {
            "q": "Bilgisayarda görüntüyü hangi parça işler?",
            "o": ["PSU", "GPU", "RAM", "BIOS pili"],
            "a": 1,
            "e": "GPU grafik işlemlerini gerçekleştirir."
        },
        {
            "q": "Bilgisayarın parçalarını birbirine bağlayan ana parça hangisidir?",
            "o": ["SSD", "CPU", "Anakart", "Monitör"],
            "a": 2,
            "e": "Anakart, donanım parçalarının iletişim kurmasını sağlar."
        }
    ],

    "orta": [
        {
            "q": "BIOS pilinin görevi nedir?",
            "o": ["Bilgisayarı soğutmak", "İşlemciyi çalıştırmak", "RAM'i hızlandırmak", "Saat ve bazı BIOS ayarlarını korumak"],
            "a": 3,
            "e": "BIOS pili, saat ve bazı firmware ayarlarının korunmasına yardımcı olur."
        },
        {
            "q": "PSU'nun açılımı ve görevi nedir?",
            "o": ["Güç kaynağı", "İşlemci", "Ekran kartı", "Bellek denetleyicisi"],
            "a": 0,
            "e": "PSU, bilgisayara gerekli elektrik gücünü sağlar."
        },
        {
            "q": "HDMI bağlantısı genellikle ne taşır?",
            "o": ["Yalnızca internet", "Ses ve görüntü", "Yalnızca elektrik", "Yalnızca dosya"],
            "a": 1,
            "e": "HDMI dijital ses ve görüntü aktarabilir."
        },
        {
            "q": "USB bağlantısının temel kullanım amacı nedir?",
            "o": ["İşlemciyi değiştirmek", "BIOS'u silmek", "Cihaz bağlantısı ve veri aktarımı", "Ekran parlaklığını artırmak"],
            "a": 2,
            "e": "USB çevre birimlerini bağlamak ve veri aktarmak için kullanılır."
        },
        {
            "q": "İşletim sisteminin temel görevi nedir?",
            "o": ["Sadece oyun açmak", "Sadece internete bağlanmak", "Elektrik üretmek", "Bilgisayar kaynaklarını yönetmek"],
            "a": 3,
            "e": "İşletim sistemi donanım ve yazılım kaynaklarını yönetir."
        },
        {
            "q": "Ethernet ne için kullanılır?",
            "o": ["Kablolu ağ bağlantısı", "Ses kaydı", "Görüntü işleme", "Veri depolama"],
            "a": 0,
            "e": "Ethernet, kablolu ağ bağlantısı teknolojisidir."
        },
        {
            "q": "Klavye hangi tür donanımdır?",
            "o": ["Çıkış", "Giriş", "Depolama", "İşlem"],
            "a": 1,
            "e": "Klavye bilgisayara veri girişi yapar."
        }
    ],

    "zor": [
        {
            "q": "BIOS/UEFI'nin bilgisayar açılırken temel görevi nedir?",
            "o": ["Dosyaları silmek", "İnternet sağlamak", "Donanımı başlatıp işletim sisteminin yüklenmesini başlatmak", "Ekran görüntüsü kaydetmek"],
            "a": 2,
            "e": "BIOS/UEFI başlangıç kontrollerini yapar ve önyükleme sürecini başlatır."
        },
        {
            "q": "İkili sayı sisteminde hangi rakamlar kullanılır?",
            "o": ["0 ve 1", "1 ve 2", "0 ile 9", "A ile F"],
            "a": 0,
            "e": "İkili sayı sistemi yalnızca 0 ve 1 kullanır."
        },
        {
            "q": "Ses kartının temel görevi nedir?",
            "o": ["İnternet bağlantısı", "Ses giriş ve çıkışını işlemek", "Dosya depolamak", "Görüntü oluşturmak"],
            "a": 1,
            "e": "Ses kartı ses sinyallerinin işlenmesini sağlar."
        },
        {
            "q": "Bilgisayar ağının temel amacı nedir?",
            "o": ["Bilgisayarları soğutmak", "Ekran çözünürlüğünü artırmak", "İşlemciyi hızlandırmak", "Cihazların iletişim kurmasını sağlamak"],
            "a": 3,
            "e": "Ağlar cihazlar arasında iletişim ve kaynak paylaşımı sağlar."
        },
        {
            "q": "Monitör hangi donanım kategorisindedir?",
            "o": ["Giriş", "Depolama", "Çıkış", "İşlem"],
            "a": 2,
            "e": "Monitör bilgisayardan gelen görüntüyü kullanıcıya gösterir."
        },
        {
            "q": "Fare (mouse) hangi donanım türüdür?",
            "o": ["Giriş", "Çıkış", "Depolama", "Güç"],
            "a": 0,
            "e": "Fare kullanıcıdan hareket ve tıklama bilgisi alır."
        }
    ]
}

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
    margin: 0;
    min-height: 100vh;
    font-family: Arial, sans-serif;
    color: white;
    background: linear-gradient(135deg, #10152f, #253b80);
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
}
.panel {
    width: 100%;
    max-width: 760px;
    background: rgba(255,255,255,.10);
    border: 1px solid rgba(255,255,255,.2);
    border-radius: 22px;
    padding: 30px;
    box-shadow: 0 15px 50px #0005;
}
h1 { text-align: center; }
.subtitle { text-align: center; color: #d7defc; }
button {
    cursor: pointer;
    border: 0;
    border-radius: 12px;
    padding: 15px;
    font-size: 17px;
    font-weight: bold;
}
.level {
    width: 100%;
    margin: 10px 0;
    color: white;
    background: #344eaa;
}
.level:hover, .option:hover { filter: brightness(1.2); }
#question { font-size: 24px; margin: 25px 0; }
.option {
    display: block;
    width: 100%;
    margin: 12px 0;
    text-align: left;
    background: #edf1ff;
    color: #17234e;
}
.option:disabled { cursor: default; }
.correct { background: #36bd78 !important; color: white; }
.wrong { background: #dc5555 !important; color: white; }
#feedback { min-height: 55px; line-height: 1.5; }
#next {
    width: 100%;
    color: white;
    background: #e19b35;
    display: none;
}
#progress {
    height: 10px;
    background: #ffffff33;
    border-radius: 10px;
    overflow: hidden;
}
#bar {
    height: 100%;
    width: 0;
    background: #42dc9b;
}
#quiz, #finish { display: none; }
.small { color: #d7defc; }
</style>
</head>
<body>
<div class="panel">
    <h1>💻 Gökay Sunum Asistanı</h1>
    <p class="subtitle">Bilgisayar donanımı bilgi yarışması</p>

    <section id="start">
        <h2>Zorluk seviyesini seç</h2>
        <button class="level" onclick="startQuiz('kolay')">🟢 Kolay</button>
        <button class="level" onclick="startQuiz('orta')">🟡 Orta</button>
        <button class="level" onclick="startQuiz('zor')">🔴 Zor</button>
        <p class="small">Sorular ve cevap seçenekleri her oyunda karıştırılır.</p>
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
        <p id="message"></p>
        <button class="level" onclick="location.reload()">Yeniden başla</button>
    </section>
</div>

<script>
let questions = [];
let index = 0;
let score = 0;
let answered = false;

async function startQuiz(level) {
    const response = await fetch('/questions', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({level})
    });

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

    document.getElementById('counter').textContent =
        `Soru ${index + 1} / ${questions.length}`;

    document.getElementById('bar').style.width =
        `${(index / questions.length) * 100}%`;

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
        document.getElementById('feedback').textContent =
            result.error || 'Cevap kontrol edilemedi.';
        answered = false;
        return;
    }

    const buttons = document.querySelectorAll('.option');
    buttons.forEach(button => button.disabled = true);

    buttons[result.correctIndex].classList.add('correct');

    if (result.correct) {
        score++;
        document.getElementById('feedback').textContent =
            '✅ Doğru! ' + result.explanation;
    } else {
        selectedButton.classList.add('wrong');
        document.getElementById('feedback').textContent =
            '❌ Yanlış. ' + result.explanation;
    }

    document.getElementById('next').style.display = 'block';
}

function nextQuestion() {
    index++;

    if (index >= questions.length) {
        document.getElementById('quiz').style.display = 'none';
        document.getElementById('finish').style.display = 'block';
        document.getElementById('score').textContent =
            `${score} / ${questions.length}`;

        document.getElementById('message').textContent =
            score === questions.length
            ? 'Mükemmel! Bütün soruları bildin!'
            : 'Güzel çalışma! Yeni bilgiler öğrenmeye devam!';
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
    data = request.get_json(silent=True) or {}
    level = data.get("level")

    if level not in QUESTIONS:
        return jsonify({"error": "Geçersiz zorluk seviyesi."}), 400

    selected = QUESTIONS[level].copy()
    random.shuffle(selected)

    # Doğru cevapların A, B, C ve D konumlarını dengeli dağıt.
    positions = [i % 4 for i in range(len(selected))]
    random.shuffle(positions)

    quiz = []
    for question, correct_position in zip(selected, positions):
        correct_text = question["o"][question["a"]]
        wrong_options = [
            option for i, option in enumerate(question["o"])
            if i != question["a"]
        ]
        random.shuffle(wrong_options)

        options = wrong_options
        options.insert(correct_position, correct_text)

        quiz.append({
            "q": question["q"],
            "o": options,
            "answer": correct_position,
            "explanation": question["e"]
        })

    session["quiz"] = quiz
    session["score"] = 0

    public_questions = [
        {"q": q["q"], "o": q["o"]} for q in quiz
    ]

    return jsonify({"questions": public_questions})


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

    q = quiz[index]
    correct = choice == q["answer"]

    if correct:
        session["score"] = session.get("score", 0) + 1

    return jsonify({
        "correct": correct,
        "correctIndex": q["answer"],
        "explanation": q["explanation"],
        "score": session.get("score", 0)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
