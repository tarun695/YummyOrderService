import React, { useState } from "react";
import { useParams, useNavigate } from "react-router";
import axios from "axios";

export default function RestaurantReview() {
  const { restid } = useParams();
  const navigate = useNavigate();

  const [rating, setRating] = useState(0); // user-selected rating
  const [hover, setHover] = useState(0);   // hover effect for stars
  const [reviewText, setReviewText] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!rating) {
      setError("Please select a rating!");
      return;
    }

    try {
      const res = await axios.post(
        `http://localhost:5000/api/customer/restaurants/${restid}/review`,
        { rating, review: reviewText },
        { withCredentials: true }
      );
      setMessage(res.data.message || "Review submitted successfully");
      setError("");
      setTimeout(() => navigate(`/restaurant/${restid}`), 1500); // redirect after submit
    } catch (err) {
      setError(err.response?.data?.error || "Something went wrong");
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-600 via-purple-600 to-blue-500 flex items-center justify-center p-6">
      <div className="bg-white rounded-2xl shadow-2xl p-8 w-full max-w-md">
        <h2 className="text-2xl font-bold text-center mb-6 text-indigo-700">
          Give Your Review
        </h2>

        {/* Stars */}
        <div className="flex justify-center mb-4">
          {[1, 2, 3, 4, 5].map((star) => (
            <svg
              key={star}
              onClick={() => setRating(star)}
              onMouseEnter={() => setHover(star)}
              onMouseLeave={() => setHover(0)}
              className={`w-10 h-10 cursor-pointer transition-colors ${
                (hover || rating) >= star ? "text-yellow-400" : "text-gray-300"
              }`}
              fill="currentColor"
              viewBox="0 0 20 20"
            >
              <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.286 3.954a1 1 0 00.95.69h4.15c.969 0 1.371 1.24.588 1.81l-3.36 2.44a1 1 0 00-.364 1.118l1.286 3.953c.3.921-.755 1.688-1.54 1.118l-3.36-2.44a1 1 0 00-1.175 0l-3.36 2.44c-.784.57-1.838-.197-1.539-1.118l1.285-3.953a1 1 0 00-.364-1.118L2.025 9.38c-.784-.57-.38-1.81.588-1.81h4.15a1 1 0 00.951-.69l1.285-3.954z" />
            </svg>
          ))}
        </div>

        {/* Review text */}
        <textarea
          value={reviewText}
          onChange={(e) => setReviewText(e.target.value)}
          placeholder="Write your review..."
          className="w-full p-3 border border-gray-300 rounded-lg mb-4 focus:outline-none focus:ring-2 focus:ring-indigo-400"
        />

        {/* Submit button */}
        <button
          onClick={handleSubmit}
          className="w-full bg-indigo-600 text-white py-3 rounded-xl font-bold hover:bg-indigo-700 transition"
        >
          Submit Review
        </button>

        {error && <p className="text-red-500 mt-3 text-center">{error}</p>}
        {message && <p className="text-green-500 mt-3 text-center">{message}</p>}
      </div>
    </div>
  );
}
