import logo from './logo.svg';
import './App.css';
import Login from "./pages/Login";
import Restaurants from "./pages/Restaurants";
import Cart from "./pages/Cart";

function App() {
  return (

    <div className="App">
      <header className="App-header">
        <img src={logo} className="App-logo" alt="logo" />
        <p>
          Edit <code>src/App.js</code> and save to reload.
        </p>
        <a
          className="App-link"
          href="https://reactjs.org"
          target="_blank"
          rel="noopener noreferrer"
        >
          Learn React
        </a>
      </header>

      <Login />
      <Restaurants />
      <Cart />
    </div>
  );
}

export default App;
