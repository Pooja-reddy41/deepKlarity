import { useState } from 'react'
import GenerateQuizTab from './tabs/GenerateQuizTab'
import HistoryTab from './tabs/HistoryTab'

export default function App(){
  const [active, setActive] = useState('generate')
  return (
    <div className="min-h-screen bg-gray-50 p-6">
      <div className="max-w-5xl mx-auto bg-white shadow rounded p-6">
        <h1 className="text-2xl font-semibold mb-4">AI Wiki Quiz Generator</h1>
        <div className="mb-4">
          <button className={`mr-2 px-4 py-2 rounded ${active==='generate'?'bg-blue-600 text-white':'bg-gray-200'}`} onClick={()=>setActive('generate')}>Generate Quiz</button>
          <button className={`px-4 py-2 rounded ${active==='history'?'bg-blue-600 text-white':'bg-gray-200'}`} onClick={()=>setActive('history')}>History</button>
        </div>
        {active==='generate'?<GenerateQuizTab />:<HistoryTab />}
      </div>
    </div>
  )
}
