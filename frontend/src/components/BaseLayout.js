import React from "react";
import { Link } from "react-router-dom";
import "./BaseLayout.css"; // Keep styles similar

const BaseLayout = ({ children, pageTitle, navLinks }) => {
  return (
    <div>
      <header id="id_header_div">
        <span id="id_site_name">FlightLog</span>
        <span id="nav_links">{navLinks}</span>
      </header>
      <div id="id_page_name">{pageTitle}</div>
      <div className="content">{children}</div>
    </div>
  );
};

export default BaseLayout;
