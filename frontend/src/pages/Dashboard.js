import React, { useState, useEffect } from "react";
import axios from "axios";
import BaseLayout from "../components/BaseLayout";

const Dashboard = () => {
  const [stats, setStats] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/api/dashboard/")
      .then(response => setStats(response.data.stats))
      .catch(error => console.error("Error fetching stats:", error));
  }, []);

  return (
    <BaseLayout
      pageTitle="Analytic Dashboard"
      navLinks={
        <>
          <Link to="/main-menu">Main Menu</Link>
          <Link to="/view-profile">My Profile</Link>
          <Link to="/logout">Logout</Link>
        </>
      }
    >
      <div className="dashboard">
        {stats.length > 0 ? stats.map((stat, index) => (
          <div key={index} className="stat-box">{stat}</div>
        )) : <p>Loading statistics...</p>}
      </div>
    </BaseLayout>
  );
};

export default Dashboard;
