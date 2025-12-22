import { useEffect, useState } from "react";
import api from "../api/axios";

export default function Restaurants() {
  const [data, setData] = useState([]);

  useEffect(() => {
    api.get("/restaurants").then(res => setData(res.data));
  }, []);

  return data.map(r => <div key={r.id}>{r.name}</div>);
}
