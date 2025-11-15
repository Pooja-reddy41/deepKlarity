import { useEffect, useState } from 'react'
import api from '../services/api'
import QuizDisplay from '../components/QuizDisplay'

export default function HistoryTab(){
  const [history, setHistory] = useState([])
  const [selected, setSelected] = useState(null)

  useEffect(()=>{
    api.getHistory().then(setHistory).catch(()=>{})
  },[])

  const openDetails = async (id)=>{
    const res = await api.getQuiz(id)
    setSelected(res.quiz_data)
  }

  return (
    <div>
      <table className="w-full table-auto mb-4">
        <thead>
          <tr className="text-left">
            <th className="p-2">ID</th>
            <th className="p-2">Title</th>
            <th className="p-2">URL</th>
            <th className="p-2">Action</th>
          </tr>
        </thead>
        <tbody>
          {history.map(h=>(
            <tr key={h.id} className="border-t">
              <td className="p-2">{h.id}</td>
              <td className="p-2">{h.title}</td>
              <td className="p-2"><a className="text-blue-600" href={h.url} target="_blank" rel="noreferrer">{h.url}</a></td>
              <td className="p-2"><button className="px-3 py-1 bg-gray-200 rounded" onClick={()=>openDetails(h.id)}>Details</button></td>
            </tr>
          ))}
        </tbody>
      </table>

      {selected && (
        <div className="mt-4">
          <h2 className="text-xl font-semibold mb-2">Quiz Details</h2>
          <QuizDisplay data={selected} />
        </div>
      )}
    </div>
  )
}
