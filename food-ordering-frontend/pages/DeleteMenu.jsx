import React, { useState } from "react";
import axios from "axios";

axios.defaults.withCredentials = true; // send cookies automatically

export default function DeleteMenu() {
  const [restaurantName, setRestaurantName] = useState("");
  const [location, setLocation] = useState("");
  const [itemName, setItemName] = useState("");

  const handleDelete = async (e) => {
    e.preventDefault();

    try {
      const res = await axios.delete(
        "http://localhost:5000/api/owner/menu/delete",
        {
          data: {
            restaurant_name: restaurantName,
            location: location,
            item_name: itemName,
          },
        }
      );

      alert("Menu item deleted successfully!");
      navigate('/')
    } catch (err) {
      console.error(err.response?.data || err.message);
      alert("Failed to delete menu item");
    }
  };

  return (
    <div className="p-6 max-w-md mx-auto bg-white rounded-lg shadow-md">
      <h2 className="text-xl font-bold mb-4">Delete Menu Item</h2>
      <form onSubmit={handleDelete} className="space-y-3">
        <input
          type="text"
          placeholder="Restaurant Name"
          className="w-full border p-2 rounded"
          value={restaurantName}
          onChange={(e) => setRestaurantName(e.target.value)}
        />
        <input
          type="text"
          placeholder="Location"
          className="w-full border p-2 rounded"
          value={location}
          onChange={(e) => setLocation(e.target.value)}
        />
        <input
          type="text"
          placeholder="Item Name"
          className="w-full border p-2 rounded"
          value={itemName}
          onChange={(e) => setItemName(e.target.value)}
        />
        <button
          type="submit"
          className="w-full bg-black text-white py-2 rounded hover:bg-gray-800"
        >
          Delete Menu
        </button>
      </form>
    </div>
  );
}
