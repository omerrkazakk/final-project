import { useState } from "react"
import "./App.css"

function App() {

  const [isRegister, setIsRegister] = useState(false)

  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")


  async function login() {

    const response = await fetch("http://127.0.0.1:8001/auth/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        email,
        password
      })
    })


    const data = await response.json()

    localStorage.setItem(
      "token",
      data.access_token
    )

    console.log(data)
  }



  async function register() {

    const response = await fetch("http://127.0.0.1:8001/auth/register", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        name,
        email,
        password
      })
    })


    const data = await response.json()

    console.log(data)

    alert("Kayıt başarılı")
    
    setIsRegister(false)
  }



  return (

    <div className="login-container">

      <h1>
        {isRegister ? "Register" : "Login"}
      </h1>


      {isRegister && (

        <input
          placeholder="Name"
          value={name}
          onChange={(e)=>setName(e.target.value)}
        />

      )}



      <input
        placeholder="Email"
        value={email}
        onChange={(e)=>setEmail(e.target.value)}
      />



      <input
        placeholder="Password"
        type="password"
        value={password}
        onChange={(e)=>setPassword(e.target.value)}
      />



      <button onClick={isRegister ? register : login}>

        {isRegister ? "Kayıt Ol" : "Giriş"}

      </button>



      <button
        className="switch"
        onClick={()=>setIsRegister(!isRegister)}
      >

        {isRegister
          ? "Zaten hesabım var"
          : "Yeni hesap oluştur"}

      </button>


    </div>

  )
}


export default App