import React, { useEffect, useState } from "react";
import { useLocation, useNavigate } from "react-router";
import axios from "axios";

export default function SearchPage() {
  const query = new URLSearchParams(useLocation().search);
  const initialLocation = query.get("location") || "";

  const [location, setLocation] = useState(initialLocation);
  const [restaurants, setRestaurants] = useState([]);
  const [filteredRestaurants, setFilteredRestaurants] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [searchName, setSearchName] = useState("");

  const navigate = useNavigate();

  const fetchRestaurants = async () => {
    if (!location.trim()) return;
    setLoading(true);
    try {
      const res = await axios.get(
        "http://localhost:5000/api/customer/restaurants",
        {
          params: { location },
          withCredentials: true,
        }
      );
      setRestaurants(res.data.restaurants || []);
      setFilteredRestaurants(res.data.restaurants || []);
      setError("");
    } catch (err) {
      setRestaurants([]);
      setFilteredRestaurants([]);
      setError(err.response?.data?.error || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRestaurants();
  }, [location]);

  // Filter restaurants by name
  useEffect(() => {
    if (!searchName.trim()) {
      setFilteredRestaurants(restaurants);
    } else {
      const filtered = restaurants.filter((r) =>
        r.name.toLowerCase().includes(searchName.toLowerCase())
      );
      setFilteredRestaurants(filtered);
    }
  }, [searchName, restaurants]);

  const handleSearch = (e) => {
    e.preventDefault();
    fetchRestaurants();
  };

  return (
    <div className="min-h-screen bg-base-200 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Search bars row */}
        <div className="flex flex-col md:flex-row justify-between items-center gap-4 mb-8">
          {/* Location Search */}
          <form onSubmit={handleSearch} className="flex w-full md:w-1/2">
            <input
              value={location}
              onChange={(e) => setLocation(e.target.value)}
              placeholder="Enter location"
              className="input input-bordered w-full rounded-r-none"
            />
            <button type="submit" className="btn btn-primary rounded-l-none">
              Search
            </button>
          </form>

          {/* Restaurant Name Search */}
          {restaurants.length > 0 && (
            <input
              type="text"
              value={searchName}
              onChange={(e) => setSearchName(e.target.value)}
              placeholder="Search by restaurant name"
              className="input input-bordered w-full md:w-1/2 shadow-md"
            />
          )}
        </div>

        {/* Loading/Error */}
        {loading && <p className="text-center">Loading restaurants...</p>}
        {error && <p className="text-center text-error">{error}</p>}

        {/* Restaurant cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
          {filteredRestaurants.map((r) => (
            <div
              key={r.id}
              className="card bg-base-100 shadow-xl hover:shadow-2xl transition"
            >
              <figure className="h-48 w-full overflow-hidden">
                <img
                  src={
                    r.image_url ||
                    "https://via.placeholder.com/300x200.png?text=Restaurant"
                  }
                  alt={r.name}
                  className="w-full h-full object-cover hover:scale-105 transition"
                />
              </figure>
              <div className="card-body">
                <h2 className="card-title text-xl font-bold">{r.name}</h2>
                <p className="text-gray-600">{r.location}</p>
                <div className="flex justify-between mt-2 text-sm text-gray-700">
                  <span>⭐ {r.rating || "New"}</span>
                  <span>{r.delivery_time_estimate} mins</span>
                </div>
                {r.opening_hours && (
                  <p className="text-gray-500 text-sm mt-1">
                    {r.opening_hours}
                  </p>
                )}
                <div className="card-actions justify-end mt-3">
                  <button
                    onClick={() => navigate(`/restaurant/${r.id}`)}
                    className="btn btn-sm btn-primary"
                  >
                    View Menu
                  </button>
                  <button
                    className="btn btn-sm btn-secondary"
                    onClick={() => navigate(`/${r.id}/review`)}
                  >
                    Give Review
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>

        {!loading && !error && filteredRestaurants.length === 0 && (
          <p className="text-center text-gray-500 mt-10">
            No restaurants found.
          </p>
        )}
      </div>
    </div>
  );
}
