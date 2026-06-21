async function sendMessage() {
    let input = document.getElementById("user-input");
    let chatBox = document.getElementById("chat-box");

    let message = input.value;
    chatBox.innerHTML += `<p><b>You:</b> ${message}</p>`;

    try {
        const response = await fetch("/chat/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();
        chatBox.innerHTML += `<p><b>Bot:</b> ${data.response}</p>`;
    }
    catch(error) {
        chatBox.innerHTML += `<p><b>Error:</b> ${error}</p>`;
        console.log(error);
    }

    input.value = "";
}