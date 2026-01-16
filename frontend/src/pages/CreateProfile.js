import React, { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import BaseLayout from "../components/BaseLayout";
import "./CreateProfile.css"; // New styles to ensure vertical layout

const CreateProfile = () => {
  const [formData, setFormData] = useState({
    dodid: "",
    password: "",
    confirmPassword: "",
    dob: "",
    mos: "",
    flt_status: "",
    rank: "",
    unit: "",
    component: "",
  });

  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);

    // Check password confirmation
  if (formData.password !== formData.confirmPassword) {
    setError("Passwords do not match.");
    return;
  }

  try {
    const response = await axios.post(
      "http://127.0.0.1:8000/api/create-profile/",  // URL must match Django API
      {
        dodid: formData.dodid,
        password: formData.password,
        confirmPassword: formData.confirmPassword,
        dob: formData.dob,
        mos: formData.mos,
        flt_status: formData.flt_status,
        rank: formData.rank,
        unit: formData.unit,
        component: formData.component,
      },
      {
        headers: {
          "Content-Type": "application/json",
        },
      }
    );

    console.log(response.data);
    alert("Profile created successfully!");
    navigate("/main-menu");
  } catch (error) {
    console.error("Profile creation failed", error);
    setError("Profile creation failed. Please check your inputs.");
  }
};

  return (
    <BaseLayout pageTitle="Create User Profile">
      <div className="content">
        <form onSubmit={handleSubmit}>
          <label>DODID:</label>
          <input type="text" name="dodid" value={formData.dodid} onChange={handleChange} required />

          <label>Password:</label>
          <input type="password" name="password" value={formData.password} onChange={handleChange} required />

          <label>Confirm Password:</label>
          <input type="password" name="confirmPassword" value={formData.confirmPassword} onChange={handleChange} required />

          <label>Date of Birth:</label>
          <input type="date" name="dob" value={formData.dob} onChange={handleChange} required />

          <label>MOS:</label>
          <input type="text" name="mos" value={formData.mos} onChange={handleChange} required />

          <label>Flight Status:</label>
          <select name="flt_status" value={formData.flt_status} onChange={handleChange} required>
            <option value="">Select Flight Status</option>
            <option value="R">Rated</option>
            <option value="NR">Non-Rated</option>
            <option value="UAS">UAS</option>
          </select>

          <label>Rank:</label>
          <select name="rank" value={formData.rank} onChange={handleChange} required>
            <option value="">Select Rank</option>
            <option value="E1">Private (E-1)</option>
            <option value="E2">Private (E-2)</option>
            <option value="E3">Private First Class (E-3)</option>
            <option value="E4">Specialist (E-4)</option>
            <option value="E5">Sergeant (E-5)</option>
            <option value="E6">Staff Sergeant (E-6)</option>
            <option value="E7">Sergeant First Class (E-7)</option>
            <option value="E8">Master Sergeant (E-8)</option>
            <option value="E9">Sergeant Major (E-9)</option>
            <option value="O1">Second Lieutenant (O-1)</option>
            <option value="O2">First Lieutenant (O-2)</option>
            <option value="O3">Captain (O-3)</option>
            <option value="O4">Major (O-4)</option>
            <option value="O5">Lieutenant Colonel (O-5)</option>
            <option value="O6">Colonel (O-6)</option>
            <option value="O7">Brigadier General (O-7)</option>
            <option value="O8">Major General (O-8)</option>
            <option value="O9">Lieutenant General (O-9)</option>
            <option value="O10">General (O-10)</option>
            <option value="WO1">Warrant Officer 1 (WO-1)</option>
            <option value="CW2">Chief Warrant Officer 2 (CW2)</option>
            <option value="CW3">Chief Warrant Officer 3 (CW3)</option>
            <option value="CW4">Chief Warrant Officer 4 (CW4)</option>
            <option value="CW5">Chief Warrant Officer 5 (CW5)</option>
          </select>

          <label>Unit:</label>
          <input type="text" name="unit" value={formData.unit} onChange={handleChange} required />

          <label>Component:</label>
          <select name="component" value={formData.component} onChange={handleChange} required>
            <option value="">Select Component</option>
            <option value="RA">Regular Army</option>
            <option value="NG">National Guard</option>
            <option value="R">Reserves</option>
          </select>

          {error && <p style={{ color: "red" }}>{error}</p>}
          <button type="submit">Save Profile</button>
        </form>
      </div>
    </BaseLayout>
  );
};

export default CreateProfile;
