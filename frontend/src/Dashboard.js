import React, { useRef, useState } from "react";
import { Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  LineElement,
  PointElement,
  LinearScale,
  Title,
  Tooltip,
  Legend,
  CategoryScale
} from "chart.js";

// Register required Chart.js components
ChartJS.register(LineElement, PointElement, LinearScale, CategoryScale, Title, Tooltip, Legend);

const Dashboard = () => {
  const chartRef = useRef(null);  // Ensure `useRef` is properly initialized
  const [display, setDisplay] = useState("Graph 1");

  const data = {
    labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    datasets: [
      {
        label: "Example Data",
        data: [10, 20, 15, 30, 25, 35],
        borderColor: "#4CAF50",
        borderWidth: 2,
        fill: false,
      },
    ],
  };

  return (
    <div className="flex items-center justify-center h-screen bg-gray-900 text-white">
      <div className="relative bg-gray-800 p-4 rounded-lg shadow-lg w-[500px] h-[500px] flex flex-col items-center">
        <div className="absolute top-0 left-1/2 transform -translate-x-1/2 flex space-x-2">
          {["A", "B", "C"].map((label) => (
            <button
              key={label}
              className="bg-gray-700 p-2 m-1 rounded hover:bg-gray-600"
              onClick={() => setDisplay(`Graph ${label}`)}
            >
              {label}
            </button>
          ))}
        </div>
        <div className="flex items-center justify-center w-full h-full">
          <div className="w-[80%] h-[80%] bg-gray-700 rounded flex items-center justify-center p-4">
            <Line ref={chartRef} data={data} />
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
