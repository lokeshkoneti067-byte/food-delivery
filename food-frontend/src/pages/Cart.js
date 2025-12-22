import api from "../api/axios";

export default function Cart() {
  const add = () => {
    api.post("/cart/add?user_id=1&menu_item_id=1&qty=1");
  };
  return <button onClick={add}>Add to Cart</button>;
}
