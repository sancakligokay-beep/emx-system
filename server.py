
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

QUESTIONS = [
    {
        "q": "CPU'nun temel görevi nedir?",
        "o": ["Görüntü göstermek", "Komutları işlemek", "Ses üretmek", "Dosya saklamak"],
        "a": 1,
        "e": "CPU bilgisayarın komutlarını işler."
    },
    {
        "q": "RAM nasıl bir bellektir?",
        "o": ["Kalıcı", "Optik", "Geçici", "Harici"],
        "a": 2,
        "e": "RAM, bilgisayar çalışırken kullanılan geçici bellektir."
    },
    {
        "q": "Anakartın görevi nedir?",
        "o": ["Parçaları birbirine bağlamak", "Yalnızca ses üretmek", "Dosya yazdırmak", "İnterneti sağlamak"],
        "a": 0,
        "e": "Anakart, bilgisayar bileşenlerini birbirine bağlar."
    },
    {
        "q": "BIOS pili ne işe yarar?",
        "o": ["Ekranı aydınlatır", "Saat ve bazı BIOS ayarlarını korur", "RAM'i hızlandırır", "İnterneti açar"],
        "a": 1,
        "e": "BIOS pili saat ve bazı BIOS ayarlarının korunmasına yardımcı olur."
    },
    {
        "q": "GPU'nun temel görevi nedir?",
        "o": ["Grafikleri işlemek", "Dosyaları sıkıştırmak", "İşletim sistemi kurmak", "Elektrik depolamak"],
        "a": 0,
        "e": "GPU grafik ve görüntü işlemlerini gerçekleştirir."
    },
    {
        "q": "SSD ne için kullanılır?",
        "o": ["Ses kaydetmek", "Veri depolamak", "Görüntü oluşturmak", "İnternete bağlanmak"],
        "a": 1,
        "e": "SSD, dosyaları ve programları depolar."
    },
    {
        "q": "HDD hangi depolama türüdür?",
        "o": ["Manyetik disk", "RAM", "İşlemci", "Ekran kartı"],
        "a": 0,
        "e": "HDD, manyetik diskler kullanan bir depolama birimidir."
    },
    {
        "q": "PSU'nun Türkçe karşılığı nedir?",
        "o": ["İşlemci", "Güç kaynağı", "Anakart", "Bellek"],
        "a": 1,
        "e": "PSU, bilgisayarın güç kaynağıdır."
    },
    {
        "q": "USB bağlantısı ne sağlar?",
        "o": ["Cihaz bağlantısı ve veri aktarımı", "Sadece görüntü", "Sadece elektrik üretimi", "İşlemci yönetimi"],
        "a": 0,
        "e": "USB cihaz bağlamak ve veri aktarmak için kullanılır."
    },
    {
        "q": "HDMI bağlantısı genellikle ne taşır?",
        "o": ["Yalnızca elektrik", "Ses ve görüntü", "Sadece internet", "Dosya sistemi"],
        "a": 1,
        "e": "HDMI dijital ses ve görüntü aktarır."
    },
    {
        "q": "İşletim sistemi ne yapar?",
        "o": ["Bilgisayar kaynaklarını yönetir", "Sadece müzik çalar", "Elektrik üretir", "Ekranı fiziksel olarak üretir"],
        "a": 0,
        "e": "İşletim sistemi donanım ve yazılım kaynaklarını yönetir."
    },
    {
        "q": "BIOS veya UEFI ne işe yarar?",
        "o": ["Bilgisayarı başlatmaya yardımcı olur", "Fotoğraf çeker", "Dosya yazdırır", "Ses kaydeder"],
        "a": 0,
        "e": "BIOS/UEFI başlangıçta donanımı başlatır ve işletim sisteminin yüklenmesine yardımcı olur."
    },
    {
        "q": "Ethernet bağlantısı ne için kullanılır?",
        "o": ["Kablolu ağ bağlantısı", "Görüntü düzenleme", "Ses üretme", "Dosya silme"],
        "a": 0,
        "e": "Ethernet kablolu ağ bağlantısı sağlar."
    },
    {
        "q": "Monitör hangi tür cihazdır?",
        "o": ["Giriş", "Çıkış", "Depolama", "İşlem"],
        "a": 1,
        "e": "Monitör bilgisayardan gelen görüntüyü gösteren çıkış cihazıdır."
    },
    {
        "q": "Klavye hangi tür cihazdır?",
        "o": ["Çıkış", "Depolama", "Giriş", "Ağ"],
        "a": 2,
        "e": "Klavye bilgisayara veri girmek için kullanılır."
    },
    {
        "q": "Fare (Mouse) ne tür bir cihazdır?",
        "o": ["Giriş", "Çıkış", "Depolama", "Güç"],
        "a": 0,
        "e": "Fare bilgisayara hareket ve tıklama bilgisi gönderir."
    },
    {
        "q": "Bilgisayardaki ses kartı ne yapar?",
        "o": ["Ses giriş ve çıkışını işler", "İnterneti hızlandırır", "Dosya depolar", "Ekran görüntüsü üretir"],
        "a": 0,
        "e": "Ses kartı ses sinyallerini işler."
    },
    {
        "q": "Bir bilgisayar ağı ne sağlar?",
        "o": ["Cihazların iletişim kurmasını", "Sadece ekran parlaklığını", "Pil üretimini", "İşlemci üretimini"],
        "a": 0,
        "e": "Bilgisayar ağı cihazlar arasında iletişim ve kaynak paylaşımı sağlar."
    },
    {
        "q": "İkilik sayı sisteminde hangi rakamlar kullanılır?",
        "o": ["1 ve 2", "0 ve 1", "0 ve 9", "2 ve 8"],
        "a": 1,
        "e": "İkilik sayı sistemi yalnızca 0 ve 1 rakamlarını kullanır."
    }
]

PAGE = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gökay AI - Bilgi Yarışması</title>
<style>
* { box-sizing: border-box; }
body {
    margin:0; min-height:100vh;
    font-family:Arial,sans-serif;
    color:white;
    background:linear-gradient(135deg,#10172f,#30206b,#075985);
    display:flex; justify-content:center; align-items:center;
    padding:20px;
}
main {
    width:100%; max-width:720px;
    background:#17233deF;
    border:1px solid #6477a8;
    border-radius:25px;
    padding:28px;
    box-shadow:0 15px 50px #0008;
}
header {display:flex;justify-content:space-between;align-items:center;gap:10px}
h1 {color:#a5b4fc;margin:0}
.pill {background:#164e63;padding:9px 14px;border-radius:20px}
.bar {height:10px;background:#334155;border-radius:20px;margin:22px 0}
#progressbar {height:10px;width:0;background:#22d3ee;border-radius:20px;transition:.3s}
#question {font-size:25px;line-height:1.4;margin:25px 0}
.option {
    display:block;width:100%;text-align:left;
    background:#283b60;color:white;
    border:2px solid transparent;
    border-radius:13px;padding:16px;margin:11px 0;
    font-size:17px;cursor:pointer;transition:.2s;
}
.option:hover {background:#394f7a;border-color:#818cf8}
.option:disabled {cursor:default;opacity:1}
.option.correct {background:#166534;border-color:#4ade80}
.option.wrong {background:#991b1b;border-color:#f87171}
#result {min-height:55px;font-size:18px;margin:20px 0}
button.main {
    background:linear-gradient(90deg,#6366f1,#0891b2);
    color:white;border:0;border-radius:12px;
    padding:14px 23px;font-size:17px;cursor:pointer;
}
footer {display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
#finish {display:none;text-align:center}
</style>
</head>
<body>
<main>
<header>
<h1>Gökay AI</h1>
<span class="pill">⭐ <span id="score">0</span> puan</span>
</header>
<p>💻 Bilgisayar Donanımları Yarışması</p>
<div class="bar"><div id="progressbar"></div></div>
<section id="quiz">
<p id="number">Soru 1 / 19</p>
<h2 id="question">Yükleniyor...</h2>
<div id="options"></div>
<div id="result"></div>
<footer>
<span class="pill" id="counter">0 / 19</span>
<button class="main" id="next" onclick="nextQuestion()" disabled>Sonraki soru →</button>
</footer>
</section>
<section id="finish">
<h2>🏆 Yarışma tamamlandı!</h2>
<h1 id="finalscore"></h1>
<p id="finalmessage"></p>
<button class="main" onclick="restart()">Yeniden başla</button>
</section>
</main>
<script>
let questions=[],index=0,score=0,answered=false;

async function loadQuestion() {
    const r=await fetch("/questions");
    questions=await r.json();
    showQuestion();
}

function showQuestion() {
    answered=false;
    const q=questions[index];
    document.getElementById("number").innerText=`Soru ${index+1} / ${questions.length}`;
    document.getElementById("question").innerText=q.q;
    document.getElementById("counter").innerText=`${index} / ${questions.length}`;
    document.getElementById("progressbar").style.width=(index/questions.length*100)+"%";
    document.getElementById("result").innerText="";
    document.getElementById("next").disabled=true;
    document.getElementById("next").innerText=index===questions.length-1?"Sonuçları gör 🏆":"Sonraki soru →";

    const area=document.getElementById("options");
    area.innerHTML="";
    q.o.forEach((option,i)=>{
        const b=document.createElement("button");
        b.className="option";
        b.innerText=["A","B","C","D"][i]+") "+option;
        b.onclick=()=>answer(i);
        area.appendChild(b);
    });
}

async function answer(choice) {
    if(answered)return;
    answered=true;
    const r=await fetch("/answer",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({index,choice})
    });
    const d=await r.json();
    if(d.correct)score++;
    document.getElementById("score").innerText=score;
    document.getElementById("result").innerText=d.message+" "+d.explanation;
    document.querySelectorAll(".option").forEach((b,i)=>{
        b.disabled=true;
        if(i===d.correctAnswer)b.classList.add("correct");
        else if(i===choice)b.classList.add("wrong");
    });
    document.getElementById("next").disabled=false;
    document.getElementById("counter").innerText=`${index+1} / ${questions.length}`;
}

function nextQuestion() {
    if(!answered)return;
    if(index===questions.length-1){finish();return;}
    index++;
    showQuestion();
}

function finish() {
    document.getElementById("quiz").style.display="none";
    document.getElementById("finish").style.display="block";
    document.getElementById("progressbar").style.width="100%";
    document.getElementById("finalscore").innerText=score+" / "+questions.length+" puan";
    document.getElementById("finalmessage").innerText=
        score>=16?"Mükemmel! Bilgisayar uzmanlığına doğru! 🌟":
        score>=10?"Çok güzel! Biraz daha çalışarak gelişebilirsin! 🎉":
        "Güzel deneme! Yeni turda daha yüksek puan alabilirsin! 💪";
}

function restart() {
    index=0;score=0;
    document.getElementById("score").innerText="0";
    document.getElementById("finish").style.display="none";
    document.getElementById("quiz").style.display="block";
    showQuestion();
}

loadQuestion();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/questions")
def get_questions():
    return jsonify([
        {"q": q["q"], "o": q["o"]}
        for q in QUESTIONS
    ])

@app.route("/answer", methods=["POST"])
def check_answer():
    data = request.get_json(silent=True) or {}

    try:
        i = int(data.get("index", -1))
        choice = int(data.get("choice", -1))
    except (ValueError, TypeError):
        return jsonify({"error": "Geçersiz cevap"}), 400

    if not 0 <= i < len(QUESTIONS):
        return jsonify({"error": "Geçersiz soru"}), 400

    q = QUESTIONS[i]
    if not 0 <= choice < len(q["o"]):
        return jsonify({"error": "Geçersiz seçenek"}), 400

    correct = choice == q["a"]

    return jsonify({
        "correct": correct,
        "correctAnswer": q["a"],
        "message": "🎉 Doğru cevap!" if correct else "❌ Yanlış cevap!",
        "explanation": q["e"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
