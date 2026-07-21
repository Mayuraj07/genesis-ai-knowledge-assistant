const input = document.getElementById("question");

input.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {
        askQuestion();
    }

});

async function askQuestion() {

    const question = input.value.trim();

    if (question === "") {

        alert("Please enter a question.");

        return;

    }

    const button = document.getElementById("askBtn");

    button.disabled = true;

    button.innerHTML = "Analyzing...";

    document.getElementById("answer").innerHTML = `
<div class="loading">
    🤖 Understanding your question...<br><br>
    🔍 Retrieving relevant knowledge...<br><br>
    🧠 Generating response...
</div>
`;

    try {

        const response = await fetch("/query", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });

        const data = await response.json();

        input.value = "";

        let contextHtml = "";

        if (data.retrieved_context && data.retrieved_context.length > 0) {

            contextHtml = `
            <details class="context-box">

                <summary>📄 Retrieved Knowledge Chunks</summary>

                <br>

                ${data.retrieved_context.map(chunk => `
                    <div class="chunk">
                        ${marked.parse(chunk)}
                    </div>
                `).join("")}

            </details>
            `;
        }

        document.getElementById("answer").innerHTML = `

<div class="answer-section">

    ${marked.parse(data.answer)}

</div>

<hr>

<div class="meta">

<p><strong>📚 Source Preview</strong></p>

<div class="source-box">

${data.source}

</div>

<br>

<p><strong>⚡ Response Time</strong></p>

<span class="badge">

${data.response_time} sec

</span>

</div>

${contextHtml}

`;

    }

    catch (error) {

        document.getElementById("answer").innerHTML = `

<div class="error">

❌ Unable to connect to the GENESIS Assistant.<br><br>

Please try again.

</div>

`;

    }

    button.disabled = false;

    button.innerHTML = "Ask GENESIS";

    input.focus();

}