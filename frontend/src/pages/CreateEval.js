import React from "react";
import Header from "../components/Header";

const CreateEval = () => {
  return (
    <div>
      <Header />
      <h2 id="id_page_name">Create Evaluation Report</h2>
      <div className="content">
        <form>
          <input type="text" placeholder="Evaluator DODID" required />
          <input type="text" placeholder="Evaluated SM DODID" required />
          <input type="text" placeholder="Flight ID" required />
          <button type="submit">Submit Evaluation</button>
        </form>
      </div>
    </div>
  );
};

export default CreateEval;
