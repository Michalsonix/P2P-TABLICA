let chatBox = document.getElementById("chatBox");
let fontSize = document.getElementById("fontSize");
let inputField = document.getElementById("msgInput");

async function fetchMessages(){
    let previousText = inputField.value;
    let res = await fetch("/messages");
    let data = await res.json();
    chatBox.innerHTML = "";
    data.forEach(msg=>{
        let div = document.createElement("div");
        div.className = "message";
        div.style.fontSize = fontSize.value;
        div.textContent = `${msg.author}\n${msg.text}`;
        chatBox.appendChild(div);
    });
    chatBox.scrollTop = chatBox.scrollHeight;
    inputField.value = previousText;
}

async function sendMessage(){
    let text = inputField.value.trim();
    if(!text) return;
    await fetch("/send", {
        method: "POST",
        headers: { 'Content-Type':'application/json' },
        body: JSON.stringify({text})
    });
    inputField.value = "";
    fetchMessages();
}

function changeFont(){
    document.querySelectorAll(".message").forEach(div=>{
        div.style.fontSize = fontSize.value;
    });
}

fetchMessages();
setInterval(fetchMessages, 3000);

inputField.addEventListener("keyup", e=>{
    if(e.key === "Enter") sendMessage();
});