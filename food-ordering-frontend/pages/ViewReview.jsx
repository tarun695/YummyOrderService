import React, { useEffect, useState } from "react";
import { useLocation, useParams } from "react-router";
import axios from "axios";

export default function ViewReview() {
  const { id } = useParams();
  const location = useLocation();
  const { item } = location.state || {}; // Menu item details from state
  const [reviews, setReviews] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  

  useEffect(() => {
    const fetchReviews = async () => {
      setLoading(true);
      try {
        const res = await axios.get(
          `http://localhost:5000/api/customer/menu/${id}/reviews`,
          { withCredentials: true }
        );
        setReviews(res.data.reviews || []);
        setError("");
      } catch (err) {
        setReviews([]);
        setError(err.response?.data?.error || "Failed to fetch reviews");
      } finally {
        setLoading(false);
      }
    };

    fetchReviews();
  }, [id]);

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      {/* Item Details */}
      {item && (
        <div className="bg-white rounded-lg shadow p-6 mb-6 flex flex-col sm:flex-row gap-6">
          <img
            src={item.image_url || "https://via.placeholder.com/150"}
            alt={item.item_name}
            className="w-full sm:w-48 h-32 object-cover rounded-md"
          />
          <div className="flex-1">
            <h1 className="text-2xl font-bold text-gray-800">{item.item_name}</h1>
            <p className="text-gray-600 mt-1">{item.description}</p>
            <p className="text-green-600 font-bold mt-2 text-lg">₹{item.price}</p>
            <div className="flex gap-2 mt-2">
              {item.discount_percentage > 0 && (
                <span className="px-2 py-1 bg-yellow-200 text-yellow-800 rounded text-sm">
                  {item.discount_percentage}% OFF
                </span>
              )}
              {item.is_special && (
                <span className="px-2 py-1 bg-red-200 text-red-800 rounded text-sm">
                  Today’s Special
                </span>
              )}
              {item.mostly_ordered && (
                <span className="px-2 py-1 bg-green-200 text-green-800 rounded text-sm">
                  Best Seller
                </span>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Reviews Section */}
      <h2 className="text-xl font-bold text-gray-800 mb-4">Reviews</h2>
      {loading && <p className="text-center mt-4">Loading reviews...</p>}
      {error && <p className="text-center mt-4 text-red-500">{error}</p>}
      {!loading && reviews.length === 0 && (
        <p className="text-center text-gray-500">No reviews yet.</p>
      )}

      <div className="space-y-4">
        {reviews.map((r, index) => (
          <div
            key={index}
            className="bg-white p-4 rounded-lg shadow border-l-4 border-gray-800"
          >
            <div className="flex justify-between items-center">
              <h3 className="font-semibold text-gray-800">{r.customer}</h3>
              <span className="text-yellow-500 font-bold">⭐ {r.rating}</span>
            </div>
            {r.review && <p className="text-gray-700 mt-2">{r.review}</p>}
            <p className="text-gray-400 text-sm mt-1">
              {new Date(r.created_at).toLocaleString()}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
