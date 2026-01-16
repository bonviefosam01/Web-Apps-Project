import React, { useState } from "react";
import Header from "../components/Header";

const ViewProfile = () => {
  const [formData, setFormData] = useState({ name: "", rank: "", contact: "", unit: "" });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  return (
    <div>
      <Header />
      <h2 id="id_page_name">View and Edit Profile</h2>
      <div className="content">
        <form>
          <label>Full Name:</label>
          <input type="text" name="name" value={formData.name} onChange={handleChange} />

          <label>Rank:</label>
          <input type="text" name="rank" value={formData.rank} onChange={handleChange} />

          <label>Contact Details:</label>
          <input type="text" name="contact" value={formData.contact} onChange={handleChange} />

          <label>Unit Assignment:</label>
          <input type="text" name="unit" value={formData.unit} onChange={handleChange} />

          <button type="submit" id="save_button">Save Changes</button>
        </form>
      </div>
    </div>
  );
};

export default ViewProfile;
