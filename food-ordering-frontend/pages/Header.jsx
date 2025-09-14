import React, { useState, useEffect } from "react";
import { useNavigate, Link } from "react-router";
import axios from "axios";

export default function Header() {
  const navigate = useNavigate();
  const [location, setLocation] = useState("");
  const [userRole, setUserRole] = useState(null);

  // Fetch user role
  useEffect(() => {
    const fetchUserRole = async () => {
      try {
        const res = await axios.get("http://localhost:5000/api/auth/me", {
          withCredentials: true,
        });
        setUserRole(res.data.role);
      } catch (err) {
        setUserRole(null);
      }
    };
    fetchUserRole();
  }, []);

  const handleSearch = () => {
    if (location.trim()) {
      navigate(`/search?location=${encodeURIComponent(location)}`);
    }
  };

  const handleRegisterClick = () => {
    if (userRole === "restaurant_owner") {
      navigate("/register-restaurant");
    } else {
      alert(
        "Only restaurant owners can register a restaurant. Please login as a restaurant owner."
      );
    }
  };

  const handleFavourites=()=>{
     if (userRole === "customer") {
      navigate("/favorites");
    } else {
      alert(
        "Only Customers can view their favourites."
      );
    }
  }

  return (
    <header className="relative bg-gradient-to-r from-orange-500 to-red-500">
      {/* Navbar */}
      <nav className="container mx-auto flex justify-between items-center py-6 px-4 md:px-0">
        <h1 className="text-white text-3xl md:text-4xl font-extrabold tracking-tight">
          FoodieHub
        </h1>
        <div className="flex items-center gap-4 md:gap-6 text-white font-semibold">
          <button
            onClick={handleFavourites}
            className="btn btn-sm btn-outline border-white text-white hover:bg-white hover:text-black transition"
          >
            Favourites
          </button>
          <Link
            to="/profile"
            className="hover:text-gray-200 transition"
          >
            Profile
          </Link>
          <div
            onClick={() => navigate("/orders")}
            className="cursor-pointer hover:text-gray-200 transition"
          >
            My Orders
          </div>
          <button
            onClick={handleRegisterClick}
            className="btn btn-sm btn-outline border-white text-white hover:bg-white hover:text-black transition"
          >
            Register Restaurant
          </button>

          <button
            onClick={() => navigate("/feedback/submit")}
            className="btn btn-sm btn-outline border-white text-white hover:bg-white hover:text-black transition"
          >
            Submit Feedback
          </button>
          <button
            onClick={() => navigate("/feedback/view")}
            className="btn btn-sm btn-outline border-white text-white hover:bg-white hover:text-black transition"
          >
            View Feedback
          </button>
          <button
            onClick={() => navigate("/login")}
            className="btn btn-sm bg-black text-white hover:bg-gray-800 transition"
          >
            Sign In
          </button>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="relative overflow-hidden">
        <div className="container mx-auto text-center pt-12 md:pt-24 px-4 md:px-0">
          <h2 className="text-4xl md:text-5xl font-bold text-white leading-tight mb-6">
            Order Food & Groceries. Discover Best Restaurants. Swiggy it!
          </h2>
          <p className="text-white text-lg md:text-xl mb-8">
            Quick delivery, top-rated restaurants, and amazing offers in your city.
          </p>

          {/* Search Bar */}
          <div className="flex justify-center items-center gap-4 max-w-xl mx-auto">
            <input
              type="text"
              value={location}
              onChange={(e) => setLocation(e.target.value)}
              placeholder="Enter your delivery location"
              className="input input-bordered input-lg w-full rounded-full text-center shadow-lg"
            />
            <button
              onClick={handleSearch}
              className="btn btn-lg btn-primary rounded-full shadow-lg hover:scale-105 transition-transform"
            >
              Search
            </button>
          </div>
        </div>

        {/* Hero Images */}
        <img
          src="https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/portal/testing/seo-home/Veggies_new.png"
          className="absolute top-10 left-10 w-32 md:w-48 opacity-80 animate-bounce"
          alt="Veggies"
        />
        <img
          src="https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/portal/testing/seo-home/Sushi_replace.png"
          className="absolute top-10 right-10 w-32 md:w-48 opacity-80 animate-bounce"
          alt="Sushi"
        />
      </div>

      {/* Promotion Banners */}
      <div className="container mx-auto grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-6 mt-12 px-4 md:px-0">
        {[
          "https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/MERCHANDISING_BANNERS/IMAGES/MERCH/2024/8/1/fa01e85b-3057-482d-9523-5289722b1df2_Food4BU.png",
          "https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/MERCHANDISING_BANNERS/IMAGES/MERCH/2024/8/16/ca34e375-f1bd-4a2e-a3e7-0a20833be83b_IM4BU1.png",
          "https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/MERCHANDISING_BANNERS/IMAGES/MERCH/2024/8/1/76c30e5a-8adb-4795-bf5b-fa64e9e9e1d3_DO4BU.png",
          "https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto/MERCHANDISING_BANNERS/IMAGES/MERCH/2024/7/31/14033c0b-8907-420b-b72a-d26cfa68dc7b_Genie4BU.png",
        ].map((src, idx) => (
          <img
            key={idx}
            src={src}
            alt={`Promo ${idx + 1}`}
            className="rounded-xl shadow-lg hover:shadow-2xl transition transform hover:scale-105 cursor-pointer"
          />
        ))}
      </div>
    </header>
  );
}
