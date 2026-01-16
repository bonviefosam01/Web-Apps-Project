import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import MainMenu from "./pages/MainMenu";
import Dashboard from "./pages/Dashboard";
import Login from "./pages/Login";
import CreateProfile from "./pages/CreateProfile";
import CreateFlight from "./pages/CreateFlight";
import CreateEval from "./pages/CreateEval";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/main-menu" element={<MainMenu />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/create-profile" element={<CreateProfile />} />
        <Route path="/create-flight" element={<CreateFlight />} />
        <Route path="/create-eval" element={<CreateEval />} />
      </Routes>
    </Router>
  );
}

export default App;
