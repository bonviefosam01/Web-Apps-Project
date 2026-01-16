import React from "react";
import { Link } from "react-router-dom";

const Header = () => {
  return (
    <div id="id_header_div">
      <span id="id_site_name">FlightLog</span>
      <span id="nav_links">
        <Link to="/">Home</Link>
        <Link to="/dashboard">Dashboard</Link>
        <Link to="/view-profile">My Profile</Link>
      </span>
    </div>
  );
};

export default Header;
