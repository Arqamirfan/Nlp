const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");
const userText = document.getElementById("userText");
const botText = document.getElementById("botText");

let recognition;

startBtn.onclick = () => {
    recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = "en-US";
    recognition.continuous = false;

    recognition.start();

    startBtn.disabled = true;
    stopBtn.disabled = false;

    recognition.onresult = async (event) => {
        const text = event.results[0][0].transcript;
        userText.innerText = text;

        const response = await fetch("/speech-to-text", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text })
        });

        const data = await response.json();
        botText.innerText = data.response;
    };

    recognition.onend = () => {
        startBtn.disabled = false;
        stopBtn.disabled = true;
    };
};

stopBtn.onclick = () => {
    if (recognition) {
        recognition.stop();
    }
};
