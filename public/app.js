async function sayHello() {
  const name = document.getElementById('nameInput').value.trim();
  const greetingEl = document.getElementById('greeting');

  try {
    const url = name ? `/api/hello?name=${encodeURIComponent(name)}` : '/api/hello';
    const response = await fetch(url);
    const data = await response.json();
    greetingEl.textContent = data.message;
  } catch (err) {
    greetingEl.textContent = 'Could not reach the server.';
  }
}

// Allow pressing Enter in the input to trigger the greeting
document.getElementById('nameInput').addEventListener('keydown', (e) => {
  if (e.key === 'Enter') sayHello();
});
