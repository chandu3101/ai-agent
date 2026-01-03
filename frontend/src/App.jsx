import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'


function App() {

  const[input, setInput] = useState('');
  //const[reply, setReply] = useState('');
  const [messages, setMessages] = useState([]);

  async function sendMessage(){
    if(!input.trim()) return;
    //Add the user message to the chat
    // const newMessages = [...messages, { sender: 'user', text: input }];
    // setMessages(newMessages);
    setMessages((prev)=>[...prev, { sender: 'user', text: input }]);


    const res = await fetch('http://localhost:8000/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message: input }),
    });

    const data = await res.json();

    //Add the AI reply to the chat
    setMessages((prev)=>[...prev, { sender: 'bot', text: data.reply }]);
    setInput('');
    setReply(data.reply);
  }



  return (
    <div style={{ padding: 20 }}>
      <h2>AI Agent UI</h2>

      <div style={{ marginBottom: 10 }}>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type your message here"
          style={{ width: '300px', marginRight: '10px' }}
          onKeyDown={(e) => e.key === 'Enter' && sendMessage()}
        />
        <button onClick={sendMessage}>Send</button>
      </div>

      <div>
        {messages.map((msg, index) => (
          <div
            key={index}
            style={{
              textAlign: msg.sender === 'user' ? 'right' : 'left',
              margin: '10px 0',
            }}
          >
            <strong>{msg.sender === 'user' ? 'You' : 'AI'}:</strong>
            <span style={{ marginLeft: 8 }}>{msg.text}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
