from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

questions = [
    {"q": "CPU'nun görevi nedir?", "a": "işlem"},
    {"q": "RAM geçici mi kalıcı mı?", "a": "geçici"},
    {"q": "Anakart ne işe yarar?", "a": "bağlamak"},
    {"q": "BIOS pilinin görevi nedir?", "a": "saat"},
    {"q": "GPU ne işler?", "a": "grafik"}
]

@app.route("/")
def home():
    return render_template_string("""
    <h1>Gökay'ın Sunum Asistanı</h1>
    <h2 id="question">Hazır mısın?</h2>
    <input id="answer" placeholder="Cevabını yaz">
    <button onclick="send()">Cevapla</button>
    <button onclick="next()">Yeni soru</button>
    <p id="result"></p>
    <p id="score">Puan: 0</p>
    <script>
    let index = -1, score = 0;
    async function next() {
      index = (index + 1) % 5;
      let r = await fetch('/question/' + index);
      let d = await r.json();
      document.getElementById('question').innerText = d.q;
      document.getElementById('result').innerText = '';
    }
    async function send() {
      let answer = document.getElementById('answer').value;
      let r = await fetch('/answer', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({index, answer})
      });
      let d = await r.json();
      if (d.correct) score++;
      document.getElementById('result').innerText = d.message;
      document.getElementById('score').innerText = 'Puan: ' + score;
    }
    next();
    </script>
    """)

@app.route("/question/<int:i>")
def get_question(i):
    if i < 0 or i >= len(questions):
        return jsonify({"error": "Soru bulunamadı"}), 404
    return jsonify({"q": questions[i]["q"]})

@app.route("/answer", methods=["POST"])
def check_answer():
    data = request.get_json()
    i = data.get("index", -1)
    answer = data.get("answer", "").lower()
    if not isinstance(i, int) or i < 0 or i >= len(questions):
        return jsonify({"correct": False, "message": "Önce soru seç!"})
    correct = questions[i]["a"] in answer
    return jsonify({
        "correct": correct,
        "message": "Doğru cevap! 🎉" if correct else "Tekrar dene!"
    })
