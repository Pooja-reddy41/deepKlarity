export default function QuizDisplay({data}) {
  if(!data) return null
  return (
    <div className="space-y-4">
      <div>
        <h2 className="text-xl font-bold">{data.title}</h2>
        <p className="text-sm text-gray-600 mb-2">{data.summary}</p>
        <div className="flex gap-2 text-xs">
          {data.related_topics?.map((t,i)=> <span key={i} className="px-2 py-1 bg-gray-100 rounded">{t}</span>)}
        </div>
      </div>

      <div className="grid gap-4">
        {data.quiz?.map((q, idx)=>(
          <div key={idx} className="p-4 border rounded">
            <div className="font-semibold">Q{idx+1}: {q.question}</div>
            <ul className="mt-2 list-decimal ml-6">
              {q.options.map((opt, i)=> <li key={i}>{opt}</li>)}
            </ul>
            <div className="mt-2 text-sm text-gray-700"><strong>Answer:</strong> {q.answer} <span className="ml-4 text-gray-500">({q.difficulty})</span></div>
            <div className="mt-1 text-gray-600 text-sm">{q.explanation}</div>
          </div>
        ))}
      </div>
    </div>
  )
}
