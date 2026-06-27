// ===============================
// MAIN GENERATE FUNCTION
// ===============================
function generate() {
    let notesInput = document.getElementById("notes");
    let outputBox = document.getElementById("outputBox");

    if (!notesInput || !outputBox) return;

    let notes = notesInput.value;
    if (!notes.trim()) return;

    outputBox.className = "output-box";
    outputBox.innerText = "Generating...";
    notesInput.value = "";

    fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ notes: notes })
    })
    .then(res => res.json())
    .then(data => {
        typeEffect(outputBox, formatText(data.result));
        loadMemory();
    })
    .catch(err => {
        outputBox.innerText = "Error generating response.";
        console.error(err);
    });
}


// ===============================
// TYPEWRITER EFFECT
// ===============================
function typeEffect(element, html) {
    let temp = document.createElement("div");
    temp.innerHTML = html;
    let text = temp.innerText;

    let i = 0;
    element.innerText = "";

    function typing() {
        if (i < text.length) {
            element.innerText += text.charAt(i);
            i++;
            setTimeout(typing, 15);
        } else {
            element.innerHTML = html;
        }
    }

    typing();
}


// ===============================
// FORMAT RESPONSE
// ===============================
function formatText(text) {
    return text
        .replace(/\n/g, "<br>")
        .replace(/Task:/g, "<br><b>Task:</b>")
        .replace(/Assignee:/g, "<br><b>Assignee:</b>")
        .replace(/Deadline:/g, "<br><b>Deadline:</b>")
        .replace(/Subject:/g, "<br><b>Subject:</b>")
        .replace(/Action Items:/g, "<br><br><b>Action Items:</b><br>");
}


// ===============================
// COPY TEXT
// ===============================
function copyText(text) {
    navigator.clipboard.writeText(text);
}


// ===============================
// DOWNLOAD TEXT
// ===============================
function downloadText(text) {
    let blob = new Blob([text], { type: "text/plain" });
    let a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "output.txt";
    a.click();
}


// ===============================
// LOAD MEMORY
// ===============================
function loadMemory() {
    let list = document.getElementById("memoryList");
    if (!list) return;

    fetch("/memory")
    .then(res => res.json())
    .then(data => {
        list.innerHTML = "";

        data.memory.forEach(item => {
            let li = document.createElement("li");
            li.innerText = item;
            list.appendChild(li);
        });
    })
    .catch(err => console.error("Memory load error:", err));
}


// ===============================
// THEME TOGGLE
// ===============================
function toggleTheme() {
    document.body.classList.toggle("light");
}


// ===============================
// INIT
// ===============================
window.onload = loadMemory;
