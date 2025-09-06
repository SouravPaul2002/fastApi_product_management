import React from 'react';
import './TaglineSection.css';

const TaglineSection = () => {
  return (
    <div className="tagline-card">
      <div className="tagline-content">
        <h3>About This Project</h3>
        <p>This project uses  FastAPI backend , react for frontend and a MySQL database.</p>
        <p>Frontend inspired by <a className="company-name" href="https://www.youtube.com/c/Telusko" target="_blank">Telusko</a></p>
        <div className="company-badge">
          <span className="powered-by">Made by</span>
          <span className="powered-by">Sourav</span>
        </div>
      </div>
    </div>
  );
};

export default TaglineSection;
