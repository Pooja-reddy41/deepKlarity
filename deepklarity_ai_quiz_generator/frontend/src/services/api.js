const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

async function postJSON(url, body){
  const res = await fetch(url, {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify(body)
  })
  if(!res.ok){
    const t = await res.text()
    throw new Error(t || 'API error')
  }
  return res.json()
}

async function getJSON(url){
  const res = await fetch(url)
  if(!res.ok) throw new Error(await res.text())
  return res.json()
}

export default {
  generateQuiz: async (url) => {
    return postJSON(`${API_BASE}/generate_quiz`, {url})
  },
  getHistory: async ()=> getJSON(`${API_BASE}/history`),
  getQuiz: async (id)=> getJSON(`${API_BASE}/quiz/${id}`)
}
