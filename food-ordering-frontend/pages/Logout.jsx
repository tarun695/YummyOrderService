import React, { useEffect, useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router";

export default function Logout() {
  const [message, setMessage] = useState("Logging you out...");
  const navigate = useNavigate();

   // Function to handle logout API call
  const handleLogout = async () => {
    try {
      console.log('kaise ho')
      const res = await axios.post(
        "http://localhost:5000/api/auth/logout",
        {},
        { withCredentials: true }
      );
      
      setMessage(res.data.message || "Successfully logged out");
      setTimeout(() => navigate("/login"), 1500); // redirect after 1.5s
    } catch (error) {
      console.log("how are you")
      
      setMessage("Error logging out. Please try again.");
      setTimeout(() => navigate("/login"), 2000);
    }
  };
  

  useEffect(() => {
    handleLogout();
  }, []);

 

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-600 via-purple-600 to-blue-500">
      <div className="bg-white/90 rounded-2xl shadow-2xl p-8 text-center">
        <h2 className="text-2xl font-bold text-indigo-700">{message}</h2>
        <p className="text-gray-600 mt-2">Redirecting...</p>
      </div>
    </div>
  );
}
