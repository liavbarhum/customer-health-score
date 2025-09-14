const API = import.meta.env.VITE_API_URL || 'http://localhost:8000'
export async function listCustomers(){
  const r = await fetch(`${API}/api/customers`)
  return r.json()
}
export async function getCustomer(id:number){
  const r = await fetch(`${API}/api/customers/${id}/health`)
  return r.json()
}
