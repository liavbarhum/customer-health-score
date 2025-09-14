import { useEffect, useState } from 'react'
import { listCustomers, getCustomer } from './api'

type Cust = { id:number; name:string; segment:string; health_score:number }

export default function App(){
  const [data, setData] = useState<Cust[]>([])
  const [selected, setSelected] = useState<any>(null)

  useEffect(()=>{ listCustomers().then(setData) },[])

  const pick = async (id:number)=> setSelected(await getCustomer(id))

  return (
    <div style={{display:'grid', gridTemplateColumns:'1fr 1fr', gap:16, padding:16}}>
      <div>
        <h2>Customers</h2>
        <table>
          <thead><tr><th>Name</th><th>Segment</th><th>Health</th></tr></thead>
          <tbody>
            {data.map(c=> (
              <tr key={c.id} onClick={()=>pick(c.id)} style={{cursor:'pointer'}}>
                <td>{c.name}</td>
                <td>{c.segment}</td>
                <td>{c.health_score.toFixed(1)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div>
        <h2>Details</h2>
        {!selected ? <p>Select a customer…</p> : (
          <div>
            <h3>{selected.name}</h3>
            <p><b>Segment:</b> {selected.segment}</p>
            <p><b>Total Score:</b> {selected.health.score}</p>
            <ul>
              {Object.entries(selected.health.components).map(([k,v])=> (
                <li key={k}>{k}: {v as number}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  )
}
