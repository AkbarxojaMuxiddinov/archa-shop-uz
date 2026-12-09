(() => {
    const panel = document.getElementById('catalog-assistant');
    const form = document.getElementById('assistant-form');
    if (!panel || !form) return;
    const input = document.getElementById('assistant-question');
    const messages = document.getElementById('assistant-messages');
    const button = form.querySelector('button');
    const count = document.getElementById('assistant-count');
    const suggestions = panel.querySelector('.assistant-suggestions');
    const text = (uz, ru) => document.documentElement.lang === 'ru' ? ru : uz;
    const prompts = {
        shade: ['Soyali hovlim uchun qanday o‘simlik tavsiya qilasiz?', 'Какие растения подойдут для тенистого двора?'],
        care: ['Archani qanday sug‘orish va parvarish qilish kerak?', 'Как поливать хвойные растения и ухаживать за ними?'],
    };
    let busy = false;
    function resize() {
        input.style.height = 'auto';
        input.style.height = Math.min(input.scrollHeight, 100) + 'px';
        count.textContent = input.value.length + '/500';
    }
    function append(role, content, typing = false) {
        const message = document.createElement('div');
        message.className = 'chat-message ' + role;
        const label = document.createElement('span');
        label.className = 'chat-message-label';
        label.textContent = role === 'user' ? text('Siz', 'Вы') : text('✦ AI maslahatchi', '✦ AI-консультант');
        const bubble = document.createElement('div');
        bubble.className = 'chat-bubble';
        if (typing) {
            bubble.classList.add('chat-typing');
            bubble.setAttribute('aria-label', text('Javob tayyorlanmoqda', 'Готовим ответ'));
            for (let i = 0; i < 3; i++) bubble.append(document.createElement('i'));
        } else {
            if (role !== 'assistant') {
                bubble.textContent = content;
            } else {
                let list;
                for (const line of content.split(/\r?\n/)) {
                    const item = line.match(/^\s*(?:[-*•]|\d+[.)])\s+(.+)/);
                    if (!line.trim()) continue;
                    const target = document.createElement(item ? 'li' : 'p');
                    if (item) {
                        if (!list) {
                            list = document.createElement('ul');
                            bubble.append(list);
                        }
                        list.append(target);
                    } else {
                        list = null;
                        bubble.append(target);
                    }
                    for (const chunk of (item ? item[1] : line).split(/(\*\*[^*\n]+\*\*)/g)) {
                        if (chunk.startsWith('**') && chunk.endsWith('**')) {
                            const strong = document.createElement('strong');
                            strong.textContent = chunk.slice(2, -2);
                            target.append(strong);
                        } else target.append(document.createTextNode(chunk));
                    }
                }
            }
        }
        message.append(label, bubble);
        messages.append(message);
        messages.scrollTop = messages.scrollHeight;
        return message;
    }
    function language() {
        input.placeholder = text('Savolingizni yozing…', 'Напишите вопрос…');
        button.setAttribute('aria-label', text('Yuborish', 'Отправить'));
    }
    language();
    document.querySelectorAll('[data-lang]').forEach(option => option.addEventListener('click', language));
    input.addEventListener('input', resize);
    input.addEventListener('keydown', event => {
        if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
            event.preventDefault();
            if (!busy) form.requestSubmit();
        }
    });
    panel.querySelectorAll('[data-prompt]').forEach(option => option.addEventListener('click', () => {
        if (busy) return;
        input.value = text(...prompts[option.dataset.prompt]);
        form.requestSubmit();
    }));
    panel.addEventListener('toggle', () => { if (panel.open) { resize(); input.focus(); } });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape' && panel.open) { panel.open = false; panel.querySelector('summary').focus(); }
    });
    form.addEventListener('submit', async event => {
        event.preventDefault();
        const question = input.value.trim();
        if (busy || !question) return;
        busy = true;
        button.disabled = true;
        panel.querySelector('.chat-welcome')?.remove();
        suggestions.hidden = true;
        append('user', question);
        input.value = '';
        resize();
        const pending = append('assistant', '', true);
        const controller = new AbortController();
        const timer = setTimeout(() => controller.abort(), 55000);
        try {
            const response = await fetch(form.action, {
                method: 'POST', credentials: 'same-origin', signal: controller.signal,
                headers: {'Content-Type': 'application/json', 'X-CSRFToken': form.querySelector('[name=csrfmiddlewaretoken]').value},
                body: JSON.stringify({question}),
            });
            const data = await response.json();
            pending.remove();
            append(response.ok ? 'assistant' : 'error', response.ok ? (data.answer || text('Javob kelmadi.', 'Нет ответа.')) : (data.error || text('Xatolik. Qayta urinib ko‘ring.', 'Ошибка. Попробуйте снова.')));
        } catch {
            pending.remove();
            append('error', text('Ulanish amalga oshmadi. Savolni qayta yuboring.', 'Не удалось подключиться. Отправьте вопрос ещё раз.'));
        } finally {
            clearTimeout(timer);
            busy = false;
            button.disabled = false;
            if (panel.open) input.focus();
        }
    });
})();
