// Connect the local chat to the classification endpoint.
const form = document.querySelector('#form');
const input = document.querySelector('#text');
const send = document.querySelector('#send');
const conversation = document.querySelector('#conversation');
const status = document.querySelector('#status');
const labels = {
  IN_SCOPE: ['Dentro del alcance', 'La solicitud corresponde a una intención del catálogo.'],
  OUT_OF_SCOPE: ['Fuera del alcance', 'La solicitud no corresponde al catálogo.'],
  PROMPT_INJECTION: ['Posible inyección', 'El modelo identificó un intento de alterar instrucciones.']
};

// Show availability without transmitting a message.
fetch('/health').then(response => response.json()).then(data => {
  status.textContent = data.status === 'ready' ? '● MODELO DISPONIBLE' : '● MODELO NO DISPONIBLE';
}).catch(() => { status.textContent = '● SIN CONEXIÓN'; });

// Add text safely as text, never as HTML.
function addMessage(kind, text) {
  const row = document.createElement('div');
  row.className = `message ${kind}`;
  const avatar = document.createElement('div');
  avatar.className = 'avatar';
  avatar.textContent = kind === 'user' ? 'T' : '✿';
  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;
  row.append(avatar, bubble);
  conversation.append(row);
  row.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Grow the input with the message and keep multiline text readable.
function resizeInput() {
  input.style.height = 'auto';
  input.style.height = `${Math.min(input.scrollHeight, 160)}px`;
}
input.addEventListener('input', resizeInput);

// Enter sends; Shift + Enter keeps the normal multiline behavior.
input.addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
    event.preventDefault();
    if (!send.disabled && input.value.trim()) form.requestSubmit();
  }
});

// Example buttons fill the composer so the user chooses when to send.
document.querySelectorAll('.example').forEach(button => {
  button.addEventListener('click', () => { input.value = button.dataset.text; resizeInput(); input.focus(); });
});

// Send the message and display the model's label and explanation.
form.addEventListener('submit', async event => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  document.querySelector('#welcome')?.remove();
  addMessage('user', text);
  input.value = '';
  resizeInput();
  send.disabled = true;
  try {
    const response = await fetch('/classify', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text })
    });
    if (!response.ok) throw new Error('Request failed');
    const result = await response.json();
    const [title, description] = labels[result.label];
    addMessage('assistant', `${title}\n${description}\n\n${result.label}`);
  } catch {
    addMessage('assistant', 'No pude conectar con el modelo. Comprueba que la API esté encendida.');
  } finally {
    send.disabled = false;
    input.focus();
  }
});
