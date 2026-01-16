import React, { useState } from "react";
import axios from "axios";
import BaseLayout from "../components/BaseLayout";
import { Link } from "react-router-dom";

const CreateFlight = () => {
  const [formData, setFormData] = useState({
    flt_id: "",
    flt_date: "",
    flt_start: "",
    flt_end: "",
    flt_hrs: "",
    mission: "",
  });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await axios.post("http://127.0.0.1:8000/api/create-flight/", formData);
      alert("Flight created successfully!");
    } catch (error) {
      console.error("Error creating flight:", error);
    }
  };

  return (
    <BaseLayout
      pageTitle="Create New Flight"
      navLinks={
        <>
          <Link to="/main-menu">Main Menu</Link>
          <Link to="/view-profile">My Profile</Link>
          <Link to="/logout">Logout</Link>
        </>
      }
    >
      <form onSubmit={handleSubmit}>
        <label>Flight ID:</label>
        <input type="text" name="flt_id" value={formData.flt_id} onChange={handleChange} required />
        <label>Flight Date:</label>
        <input type="date" name="flt_date" value={formData.flt_date} onChange={handleChange} required />
        <button type="submit">Submit Flight</button>
      </form>
    </BaseLayout>
  );
};

export default CreateFlight;
