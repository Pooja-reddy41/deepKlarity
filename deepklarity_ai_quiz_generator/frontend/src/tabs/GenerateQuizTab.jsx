import { useState } from 'react'
import api from '../services/api'
import QuizDisplay from '../components/QuizDisplay'

export default function GenerateQuizTab(){
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleGenerate = async () => {
    setError(null)
    if(!url.trim()){ setError('Please enter a Wikipedia URL'); return }
    setLoading(true)
    try{
      const res = await api.generateQuiz(url)
      setResult(res.quiz)
    }catch(e){
      setError(e.message || 'Error generating quiz')
    }finally{ setLoading(false) }
  }

  return (
    <div>
      <div className="flex gap-2 mb-4">
        <input className="flex-1 border rounded p-2" value={url} onChange={e=>setUrl(e.target.value)} placeholder="https://en.wikipedia.org/wiki/Alan_Turing" />
        <button onClick={handleGenerate} className="px-4 py-2 bg-blue-600 text-white rounded">{loading?'Generating...':'Generate Quiz'}</button>
      </div>
      {error && <div className="mb-4 text-red-600">{error}</div>}
      {result && <QuizDisplay data={result} />}
    </div>
  )
}
