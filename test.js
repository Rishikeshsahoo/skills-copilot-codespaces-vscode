// Simple test for the /api/hello endpoint
const assert = require('assert');
const http = require('http');

function request(path) {
  return new Promise((resolve, reject) => {
    http.get(`http://localhost:3001${path}`, (res) => {
      let data = '';
      res.on('data', (chunk) => (data += chunk));
      res.on('end', () => resolve({ status: res.statusCode, body: JSON.parse(data) }));
    }).on('error', reject);
  });
}

async function runTests() {
  // Start the app on a test port
  process.env.PORT = 3001;
  const app = require('./index');

  // Give the server a moment to start
  await new Promise((r) => setTimeout(r, 200));

  let passed = 0;

  // Test 1: default greeting
  const res1 = await request('/api/hello');
  assert.strictEqual(res1.status, 200);
  assert.strictEqual(res1.body.message, 'Hello, World!');
  console.log('✅ Test 1 passed: default greeting');
  passed++;

  // Test 2: custom name
  const res2 = await request('/api/hello?name=Copilot');
  assert.strictEqual(res2.status, 200);
  assert.strictEqual(res2.body.message, 'Hello, Copilot!');
  console.log('✅ Test 2 passed: custom name greeting');
  passed++;

  console.log(`\n${passed} tests passed.`);
  process.exit(0);
}

runTests().catch((err) => {
  console.error('❌ Test failed:', err.message);
  process.exit(1);
});
