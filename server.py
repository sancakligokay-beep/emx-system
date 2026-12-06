
from flask import Flask, jsonify, request, render_template_string
import unicodedata
import re

app = Flask(__name__)

QUESTIONS = [
    {
        "q": "CPU'nun görevi nedir?",
        "keywords": ["işlem", "komut", "veri", "hesaplama"],
        "answers": [
            "İşlemci bilgisayarın komutlarını işler ve işlemleri yürütür."
        ]
    },
    {
        "q": "RAM geçici mi kalıcı mı?",
        "keywords": ["geçici", "çalışan", "program", "veri"],
        "answers": [
            "RAM bilgisayar çalışırken kullanılan geçici bellektir."
        ]
    },
    {
        "q": "Anakart ne işe yarar?",
        "keywords": ["parça", "bağla", "iletişim", "bileşen"],
        "answers": [
            "Anakart bilgisayar parçalarını birbirine bağlar ve iletişimlerini sağlar."
        ]
    },
    {
        "q": "BIOS pilinin görevi nedir?",
        "keywords": ["saat", "tarih", "ayar", "koru"],
        "answers": [
            "BIOS pili bilgisayarın saatini ve bazı BIOS ayarlarını korumaya yardımcı olur."
        ]
    },
    {
        "q": "GPU ne işe yarar?",
        "keywords": ["grafik", "görüntü", "işle"],
        "answers": [
            "GPU grafik ve görüntü işlemlerini gerçekleştirir."
        ]
    }
]

def normalize(text):
    text = str(text).lower().strip()
    text = text.replace("ı", "i")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(
        c for c in text
        if not unicodedata.combining(c)
    )
    text = re.sub(r"[^a-z0-9 ]", " ", text)
    return " ".join(text.split())

def evaluate(question, answer):
    answer = normalize(answer)

    if not answer:
        return "empty"

    keywords = question["keywords"]
    matched = [
        word for word in keywords
        if normalize(word) in answer
    ]

    ratio = len(matched) / len(keywords)

    if ratio >= 0.50:
        return "correct"

    if ratio >= 0.25:
        return "partial"

    return "wrong"


PAGE = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gökay'ın Sunum Asistanı</title>
<style>
body {
    background:#101827;
    color:white;
    font-family:Arial,sans-serif;
    text-align:center;
    padding:25px;
}
main {
    max-width:650px;
    margin:50px auto;
    background:#1e293b;
    padding:30px;
    border-radius:20px;
}
h1 {color:#60a5fa;}
input {
    width:90%;
    padding:15px;
    border-radius:10px;
    border:0;
    margin:15px 0;
    font-size:17px;
}
button {
    padding:13px 22px;
    margin:6px;
    border:0;
    border-radius:10px;
    cursor:pointer;
    background:#2563eb;
    color:white;
    font-size:16px;
}
#result {font-size:19px;margin:25px;}
</style>
</head>
<body>
<main>
<h1>Gökay'ın Sunum Asistanı</h1>
<p>Bilgisayar Donanımları Bilgi Yarışması</p>
<h2 id="question">Hazırlanıyor...</h2>
<input id="answer" placeholder="Cevabını buraya yaz">
<br>
<button onclick="sendAnswer()">Cevapla</button>
<button onclick="nextQuestion()">Sonraki Soru</button>
<p id="result"></p>
<h3 id="score">Puan: 0</h3>
<p id="progress"></p>
<button onclick="window.open('https://chatgpt.com','_blank')">
ChatGPT'yi Aç
</button>
</main>
<script>
let index = -1;
let score = 0;
let answered = false;
const total = 5;

async function nextQuestion() {
    index = (index + 1) % total;
    answered = false;

    document.getElementById("answer").value = "";
    document.getElementById("result").innerText = "";

    const response = await fetch("/question/" + index);
    const data = await response.json();

    document.getElementById("question").innerText = data.q;
    document.getElementById("progress").innerText =
        "Soru " + (index + 1) + " / " + total;
}

async function sendAnswer() {
    if (answered) {
        document.getElementById("result").innerText =
            "Bu soruyu zaten cevapladın. Sonraki soruya geç!";
        return;
    }

    const answer = document.getElementById("answer").value;

    const response = await fetch("/answer", {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({index:index, answer:answer})
    });

    const data = await response.json();

    document.getElementById("result").innerText = data.message;

    if (data.status === "correct") {
        score++;
        answered = true;
    } else if (data.status === "partial") {
        document.getElementById("result").innerText +=
            " Biraz daha açıklamayı dene.";
    } else if (data.status === "wrong") {
        answered = true;
    }

    document.getElementById("score").innerText =
        "Puan: " + score;
}

nextQuestion();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/question/<int:i>")
def get_question(i):
    if i < 0 or i >= len(QUESTIONS):
        return jsonify({"error":"Soru bulunamadı"}), 404

    return jsonify({"q":QUESTIONS[i]["q"]})

@app.route("/answer", methods=["POST"])
def check_answer():
    data = request.get_json(silent=True) or {}

    try:
        i = int(data.get("index", -1))
    except (ValueError, TypeError):
        return jsonify({"status":"wrong","message":"Geçersiz soru."})

    if i < 0 or i >= len(QUESTIONS):
        return jsonify({"status":"wrong","message":"Soru bulunamadı."})

    status = evaluate(
        QUESTIONS[i],
        data.get("answer", "")
    )

    if status == "correct":
        message = "Doğru cevap! Harika! 🎉"
    elif status == "partial":
        message = "Cevabın kısmen doğru. Biraz daha açıkla!"
    elif status == "empty":
        message = "Önce bir cevap yazmalısın."
    else:
        message = "Bu cevap doğru görünmüyor. Tekrar düşün!"

    return jsonify({
        "status":status,
        "message":message,
        "explanation":QUESTIONS[i]["answers"][0]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
