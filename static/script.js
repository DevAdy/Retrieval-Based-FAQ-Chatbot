document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.getElementById("chat-form");
    const userInput = document.getElementById("user-input");
    const chatMessages = document.getElementById("chat-messages");

    function formatTime() {
        const now = new Date();
        return now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }

    function appendMessage(isUser, text, confidence = null, suggestions = null) {
        const msgDiv = document.createElement("div");
        msgDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
        
        let metaHtml = `<span class="message-meta">${formatTime()}`;
        if (confidence !== null) {
            metaHtml += ` • Conf: ${Math.round(confidence * 100)}%`;
        }
        metaHtml += `</span>`;
        
        msgDiv.innerHTML = `
            <div class="message-content">
                <p>${text}</p>
                ${metaHtml}
            </div>
        `;
        
        if (suggestions && suggestions.length > 0) {
            const suggestionsContainer = document.createElement("div");
            suggestionsContainer.className = "suggestions-container";
            suggestions.forEach(suggestion => {
                const btn = document.createElement("button");
                btn.className = "suggestion-btn";
                btn.textContent = suggestion;
                btn.onclick = () => {
                   userInput.value = suggestion;
                   handleQuery(suggestion);
                };
                suggestionsContainer.appendChild(btn);
            });
            msgDiv.querySelector(".message-content").appendChild(suggestionsContainer);
        }
        
        chatMessages.appendChild(msgDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function addTypingIndicator() {
        const msgDiv = document.createElement("div");
        msgDiv.className = "message bot-message typing-container";
        msgDiv.id = "typing-indicator";
        msgDiv.innerHTML = `
            <div class="message-content">
                <div class="typing-indicator">
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                </div>
            </div>
        `;
        chatMessages.appendChild(msgDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function removeTypingIndicator() {
        const indicator = document.getElementById("typing-indicator");
        if (indicator) {
            indicator.remove();
        }
    }
    
    async function handleQuery(query) {
        if (!query) return;

        // Append user message
        appendMessage(true, query);
        userInput.value = "";
        
        // Show typing indicator
        addTypingIndicator();

        try {
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ query })
            });

            const data = await response.json();
            
            removeTypingIndicator();
            
            if (response.ok) {
                appendMessage(false, data.answer, data.confidence, data.suggestions);
            } else {
                appendMessage(false, "Sorry, I encountered an error. Please try again later.");
            }
        } catch (error) {
            removeTypingIndicator();
            appendMessage(false, "Could not connect to the server. Please ensure the backend is running.");
        }
    }

    chatForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const query = userInput.value.trim();
        handleQuery(query);
    });
});
