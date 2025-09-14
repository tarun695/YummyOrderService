import React, { useState } from "react";
import axios from "axios";

export default function SubmitFeedback() {
  const [restaurantName, setRestaurantName] = useState("");
  const [message, setMessage] = useState("");
  const [success, setSuccess] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!restaurantName.trim() || !message.trim()) {
      setError("Both restaurant name and feedback are required");
      return;
    }

    try {
      const res = await axios.post(
        "http://localhost:5000/api/customer/feedback",
        { restaurant_name: restaurantName, message },
        { withCredentials: true }
      );
      setSuccess(res.data.message || "Feedback submitted successfully");
      setError("");
      setRestaurantName("");
      setMessage("");
    } catch (err) {
      setError(err.response?.data?.error || "Failed to submit feedback");
      setSuccess("");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 p-6">
      <div className="max-w-md w-full bg-white p-8 rounded-xl shadow-lg">
        <h2 className="text-2xl font-bold mb-4">Submit Feedback</h2>

        {success && <p className="text-green-600 mb-4">{success}</p>}
        {error && <p className="text-red-600 mb-4">{error}</p>}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block mb-1">Restaurant Name</label>
            <input
              type="text"
              value={restaurantName}
              onChange={(e) => setRestaurantName(e.target.value)}
              className="w-full border rounded px-3 py-2"
              placeholder="Enter restaurant name"
              required
            />
          </div>

          <div>
            <label className="block mb-1">Message</label>
            <textarea
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              className="w-full border rounded px-3 py-2"
              placeholder="Write your feedback..."
              required
            />
          </div>

          <button
            type="submit"
            className="w-full bg-orange-500 text-white py-2 rounded-lg hover:bg-orange-600 transition"
          >
            Submit Feedback
          </button>
        </form>
      </div>
    </div>
  );
}
