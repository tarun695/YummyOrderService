import React, { useEffect, useState } from "react";
import axios from "axios";

export default function ViewFeedback({ restaurantId }) {
  const [feedbacks, setFeedbacks] = useState([]);

  useEffect(() => {
    const fetchFeedback = async () => {
      try {
        const res = await axios.get(`http://localhost:5000/api/owner/feedback/${restaurantId}`, { withCredentials: true });
        setFeedbacks(res.data.feedbacks);
      } catch (err) {
        console.error(err);
      }
    };
    fetchFeedback();
  }, [restaurantId]);

  return (
    <div className="p-4 bg-white rounded shadow max-w-md mx-auto">
      <h2 className="font-bold text-xl mb-2">Customer Feedback</h2>
      {feedbacks.length === 0 && <p>No feedback yet.</p>}
      {feedbacks.map((f, idx) => (
        <div key={idx} className="border-b py-2">
          <p><b>{f.customer}</b> ({new Date(f.created_at).toLocaleString()}):</p>
          <p>{f.message}</p>
        </div>
      ))}
    </div>
  );
}
