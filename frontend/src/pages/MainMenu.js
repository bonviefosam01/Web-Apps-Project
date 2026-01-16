import React from "react";
import { Link } from "react-router-dom";
import BaseLayout from "../components/BaseLayout";

const MainMenu = () => {
  return (
    <BaseLayout
      pageTitle="Main Menu"
      navLinks={
        <>
          <Link to="/view-profile">My Profile</Link>
          <Link to="/logout">Logout</Link>
        </>
      }
    >
      <h2>Flight Logging Actions</h2>
      <Link to="/create-flight">
        <button id="create_flight_button">Create New Flight Log</button>
      </Link>

      <h2>Flight Analysis Actions</h2>
      <Link to="/dashboard">
        <button id="dashboard_button">View Analytic Dashboard</button>
      </Link>
    </BaseLayout>
  );
};

export default MainMenu;
