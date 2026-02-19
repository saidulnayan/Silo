/* -------- Toggle Button ---------*/
function toggleSidebar() {
    document.getElementById('sidebar').classList.toggle('hidden');
}


    function toggleSidebar() {
        document.getElementById('sidebar').classList.toggle('sidebar-active');
    }

    function autoResize(el) {
        el.style.height = 'auto';
        el.style.height = (el.scrollHeight) + 'px';
    }

    function handleKey(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendRequest();
        }
    }

    function previewFiles() {
        const container = document.getElementById('file-previews');
        container.innerHTML = '';
        Array.from(document.getElementById('file-input').files).forEach(file => {
            const badge = document.createElement('div');
            badge.className = "bg-[#2b2c2f] text-xs p-1 px-3 rounded-full border border-gray-600 flex items-center gap-2";
            badge.innerHTML = `<i class="fas fa-file-alt"></i> ${file.name}`;
            container.appendChild(badge);
        });
    }

    async function sendRequest() {
        const input = document.getElementById('prompt');
        const text = input.value.trim();
        if (!text) return;

        const win = document.getElementById('chat-window');
        // Add user message
        win.innerHTML = `<div class="flex justify-end w-full"><div class="bg-[#2b2c2f] p-4 rounded-2xl max-w-xl shadow-md">${text}</div></div>` + win.innerHTML;
        
        input.value = '';
        autoResize(input);
        document.getElementById('file-previews').innerHTML = '';

        const formData = new FormData();
        formData.append('prompt', text);
        formData.append('domain', document.getElementById('domain').value);

        try {
            const res = await fetch('/process', { method: 'POST', body: formData });
            const data = await res.json();
            
            // ADD AI RESPONSE
            const aiMsg = `
                <div class="flex flex-col gap-2 max-w-2xl">
                    <span class="text-blue-400 font-bold text-xs">LOGIC SKELETON</span>
                    <div class="text-lg text-gray-200">${data.logic_skeleton || "Error: Response undefined"}</div>
                </div>`;
            win.innerHTML = aiMsg + win.innerHTML;
        } catch (err) {
            win.innerHTML = `<div class="text-red-400">Connection Error</div>` + win.innerHTML;
        }
    }

async function startSynthesis() {
            const problem = document.getElementById('problemInput').value;
            if(!problem) return alert("Please enter a problem");

            // UI State
            document.getElementById('loading').classList.remove('hidden');
            document.getElementById('resultsSection').classList.add('hidden');
            document.getElementById('skeletonOutput').innerText = "Analyzing...";

            try {
                const response = await fetch('/synthesize', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({ problem: problem })
                });

                const data = await response.json();

                // 1. Show Skeleton
                document.getElementById('skeletonOutput').innerText = data.skeleton;

                // 2. Build Leaderboard
                const matchList = document.getElementById('matchList');
                matchList.innerHTML = '';
                data.matches.forEach(m => {
                    matchList.innerHTML += `
                        <div class="p-3 bg-slate-700 rounded-lg border-l-4 border-green-500">
                            <div class="flex justify-between text-xs mb-1">
                                <span class="font-bold uppercase">${m.source}</span>
                                <span class="text-green-400">Score: ${m.score}</span>
                            </div>
                            <p class="text-xs text-slate-400 line-clamp-3">${m.content}</p>
                        </div>
                    `;
                });

                // 3. Show Suggestion
                document.getElementById('suggestionOutput').innerHTML = data.suggestion.replace(/\n/g, '<br>');

                document.getElementById('resultsSection').classList.remove('hidden');
            } catch (err) {
                alert("Error connecting to server.");
            } finally {
                document.getElementById('loading').classList.add('hidden');
            }
        }