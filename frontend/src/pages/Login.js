import React, { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import axios from "axios";
import BaseLayout from "../components/BaseLayout";

const Login = () => {
  const [formData, setFormData] = useState({ dodid: "", password: "" });
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
  
    try {
      const response = await axios.post(
        "/api/login/",
        {
          dodid: formData.dodid.trim(),  // Ensure no extra spaces
          password: formData.password,
        },
        {
          headers: {
            "Content-Type": "application/json",
          },
        }
      );
  
      console.log("Response:", response.data);
      alert("Login successful!");
      navigate("/main-menu");
    } catch (error) {
      console.error("Login failed:", error.response ? error.response.data : error);
      setError("Invalid credentials. Please try again.");
    }
  };

  return (
    <BaseLayout pageTitle="Login" navLinks={<Link to="/create-profile">Create New Profile</Link>}>
      <div className="login-container">
        <form onSubmit={handleSubmit}>
          <label>DODID:</label>
          <input type="text" name="dodid" value={formData.dodid} onChange={handleChange} required />
          <label>Password:</label>
          <input type="password" name="password" value={formData.password} onChange={handleChange} required />
          {error && <p style={{ color: "red" }}>{error}</p>}
          <button id="id_login_button" type="submit">Login</button>
        </form>
      </div>
    </BaseLayout>
  );
};

export default Login;
