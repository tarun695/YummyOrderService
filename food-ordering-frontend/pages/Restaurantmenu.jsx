import React, { useEffect, useState, useRef } from "react";
import { useParams } from "react-router";
import axios from "axios";
import FoodItem from "./FoodItem";
import toast from "react-hot-toast";

export default function RestaurantMenu() {
  const { id } = useParams();
  const [menu, setMenu] = useState([]);
  const [reviews, setReviews] = useState([]);
  const [loadingMenu, setLoadingMenu] = useState(true);
  const [loadingReviews, setLoadingReviews] = useState(false);
  const [errorMenu, setErrorMenu] = useState("");
  const [errorReviews, setErrorReviews] = useState("");

  const reviewsRef = useRef(null);

   useEffect(() => {
    toast("💡 Tip: Click on the food image to view reviews!", {
      duration: 4000,
      style: { background: "#fef9c3", color: "#000" },
    })
     setTimeout(() => {
      toast("🛒 Tip: Click on the cart to view checkout!", {
        duration: 4000,
      });
    }, 4500);
  
  }, []);
  // Fetch menu
  useEffect(() => {
    const fetchMenu = async () => {
      try {
        const res = await axios.get(
          `http://localhost:5000/api/customer/restaurants/${id}/menu`,
          { withCredentials: true }
        );
        setMenu(res.data.menu || []);
        setErrorMenu("");
      } catch (err) {
        setMenu([]);
        setErrorMenu(err.response?.data?.error || "Failed to fetch menu");
      } finally {
        setLoadingMenu(false);
      }
    };

    fetchMenu();
  }, [id]);

  // Fetch reviews
  const fetchReviews = async () => {
    setLoadingReviews(true);
    try {
      const res = await axios.get(
        `http://localhost:5000/api/customer/restaurants/${id}/reviews`,
        { withCredentials: true }
      );
      setReviews(res.data.reviews || []);
      setErrorReviews("");
    } catch (err) {
      setReviews([]);
      setErrorReviews(err.response?.data?.error || "Failed to fetch reviews");
    } finally {
      setLoadingReviews(false);
    }
  };

  const handleScrollToReviews = () => {
    fetchReviews();
    if (reviewsRef.current) {
      reviewsRef.current.scrollIntoView({ behavior: "smooth" });
    }
  };

  if (loadingMenu) return <p className="text-center mt-6">Loading menu...</p>;
  if (errorMenu) return <p className="text-center mt-6 text-red-500">{errorMenu}</p>;

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <div className="flex justify-between items-center mt-6 mb-6 px-2">
        {/* Reviews Title on Left */}
        <div
            className="cursor-pointer"
            onClick={handleScrollToReviews}
        >
            <h2 className="text-2xl font-bold text-orange-500 hover:text-orange-600 transition">
            Reviews
            </h2>
            
        </div>

        {/* Menu Title on Right */}
        <h1 className="text-3xl font-bold text-gray-800">Menu</h1>
        </div>

      <div className="space-y-6">
        {menu.map((item) => (
          <FoodItem key={item.item_name} item={item} />
        ))}
      </div>

      
      {/* Reviews Section */}
      <div ref={reviewsRef} className="mt-6">
        {loadingReviews && <p className="text-center mt-4">Loading reviews...</p>}
        {errorReviews && <p className="text-center mt-4 text-red-500">{errorReviews}</p>}
        {reviews.length === 0 && !loadingReviews && (
          <p className="text-center mt-4 text-gray-500">No reviews yet.</p>
        )}
        {reviews.map((r, index) => (
          <div
            key={index}
            className="bg-white p-4 rounded-lg shadow mb-4 border-l-4 border-orange-500"
          >
            <div className="flex justify-between items-center">
              <h3 className="font-semibold text-lg">{r.customer}</h3>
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


