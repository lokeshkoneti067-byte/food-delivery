import api from "../api/axios";

export default function Login() {
  const login = async () => {
    const res = await api.post("/auth/login", {
      email: "test@test.com",
      password: "1234",
      role: "customer"
    });
    localStorage.setItem("access", res.data.access_token);
    localStorage.setItem("refresh", res.data.refresh_token);
  };

  return <button onClick={login}>Login</button>;
}
