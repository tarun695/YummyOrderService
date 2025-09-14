import React, { useState } from "react";
import { useLocation, useParams, useNavigate, Link } from "react-router";
import axios from "axios";



export default function RestaurantMenuManagement() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { state } = useLocation();
  const restaurant = state?.restaurant || null;

  const [formData, setFormData] = useState({
    cuisine_name: "",
    item_name: "",
    description: "",
    price: "",
    discount_percentage: "",
    is_special: false,
    image: null,
  });

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleChange = (e) => {
    const { name, value, type, checked, files } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]:
        type === "checkbox" ? checked : type === "file" ? files[0] : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!restaurant) {
      setError("Restaurant details missing. Open this page from My Orders.");
      return;
    }

    try {
      const fd = new FormData();
      fd.append("restaurant_name", restaurant.name);
      fd.append("location", restaurant.location);
      fd.append("cuisine_name", formData.cuisine_name);
      fd.append("item_name", formData.item_name);
      fd.append("description", formData.description);
      fd.append("price", formData.price);
      fd.append("discount_percentage", formData.discount_percentage || 0);
      fd.append("is_special", formData.is_special);
      if (formData.image) fd.append("image", formData.image);

      const res = await axios.post("http://localhost:5000/api/owner/menu", fd, {
        headers: { "Content-Type": "multipart/form-data" },
        withCredentials: true,
      });

      setMessage(res.data.message || "Menu item added");
      setError("");
      setFormData({
        cuisine_name: "",
        item_name: "",
        description: "",
        price: "",
        discount_percentage: "",
        is_special: false,
        image: null,
      });
    } catch (err) {
      setMessage("");
      setError(err.response?.data?.error || "Failed to add menu item");
    }
  };

  if (!restaurant) {
    return (
      <>
        
        <div className="min-h-screen flex items-center justify-center p-6">
          <div className="max-w-md w-full bg-white shadow rounded-xl p-6 text-center">
            <p className="text-red-600 mb-4">
              Restaurant info not found. Please go to <b>My Orders</b> and click
              <i> Manage Menu</i> again.
            </p>
            <button className="btn" onClick={() => navigate("/owner/orders")}>
              Go to My Orders
            </button>
          </div>
        </div>
      </>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="w-full bg-black text-white flex justify-between items-center px-6 py-3 shadow-md">
      <Link
        to={`/owner/restaurant/${id}/update`}
        className="bg-white text-black px-4 py-2 rounded-lg font-semibold hover:bg-gray-200 transition"
      >
        Update Item
      </Link>
      <Link
        to={`/owner/restaurant/${id}/delete`}
        className="bg-white text-black px-4 py-2 rounded-lg font-semibold hover:bg-gray-200 transition"
      >
        Delete Item
      </Link>
    </nav>

      <div className="max-w-2xl mx-auto bg-white p-8 mt-6 rounded-xl shadow-lg">
        <div className="mb-4">
          <h1 className="text-2xl font-bold">Menu Management</h1>
          <p className="text-gray-600">
            Add items to <b>{restaurant.name}</b> — {restaurant.location}
          </p>
        </div>

        {message && <p className="text-green-600 mb-4">{message}</p>}
        {error && <p className="text-red-600 mb-4">{error}</p>}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block mb-1">Cuisine</label>
            <input
              type="text"
              name="cuisine_name"
              value={formData.cuisine_name}
              onChange={handleChange}
              className="w-full border rounded px-3 py-2"
              placeholder="e.g., Chinese, Italian"
              required
            />
          </div>

          <div>
            <label className="block mb-1">Item Name</label>
            <input
              type="text"
              name="item_name"
              value={formData.item_name}
              onChange={handleChange}
              className="w-full border rounded px-3 py-2"
              placeholder="e.g., Hakka Noodles"
              required
            />
          </div>

          <div>
            <label className="block mb-1">Description</label>
            <textarea
              name="description"
              value={formData.description}
              onChange={handleChange}
              className="w-full border rounded px-3 py-2"
              placeholder="Optional short description"
            />
          </div>

          <div>
            <label className="block mb-1">Price</label>
            <input
              type="number"
              name="price"
              value={formData.price}
              onChange={handleChange}
              className="w-full border rounded px-3 py-2"
              min="1"
              step="0.01"
              required
            />
          </div>

          <div>
            <label className="block mb-1">Image</label>
            <input
              type="file"
              name="image"
              accept="image/*"
              onChange={handleChange}
              className="w-full"
            />
            <p className="text-xs text-gray-500 mt-1">
              Optional. If provided, it will be uploaded to Cloudinary.
            </p>
          </div>

          <div>
            <label className="block mb-1">Discount %</label>
            <input
              type="number"
              name="discount_percentage"
              value={formData.discount_percentage}
              onChange={handleChange}
              className="w-full border rounded px-3 py-2"
              min="0"
              max="100"
              placeholder="0–100"
            />
          </div>

          <div className="flex items-center">
            <input
              type="checkbox"
              name="is_special"
              checked={formData.is_special}
              onChange={handleChange}
              className="mr-2"
            />
            <label>Mark as Special</label>
          </div>

          <button
            type="submit"
            className="w-full bg-orange-500 text-white py-2 rounded-lg hover:bg-orange-600 transition"
          >
            Add Menu Item
          </button>
        </form>
      </div>
    </div>
  );
}
