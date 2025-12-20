import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'


function App() {

  const[input, setInput] = useState('');
  const[reply, setReply] = useState('');

  async function sendMessage(){
    const res = await fetch('http://localhost:7000/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message: input }),
    });

    const data = await res.json();
    setReply(data.reply);
  }



  return (
    <div style={{ padding: 20 }}>
      <h2>AI Agent UI</h2>
      
      <input 
        type="text" 
        value={input} 
        onChange={(e) => setInput(e.target.value)} 
        placeholder="Type your message here" 
        style={{ width: '300px', marginRight: '10px' }}
      />
      <button onClick={sendMessage}>Send</button>

      {reply && (
        <div style={{ marginTop: 20 }}>
          <strong>AI Reply:</strong>
          <p>{reply}</p>
        </div>
      )}

    </div>
  );
}

export default App;
