import React, { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router";

axios.defaults.withCredentials = true; // always send cookies

export default function UpdateMenu() {
  const [restaurantName, setRestaurantName] = useState("");
  const [location, setLocation] = useState("");
  const [oldItemName, setOldItemName] = useState("");
  const [newItemName, setNewItemName] = useState("");
  const [description, setDescription] = useState("");
  const [price, setPrice] = useState("");
  const [isAvailable, setIsAvailable] = useState(true);
  const [discountPercentage, setDiscountPercentage] = useState(0);
  const [isSpecial, setIsSpecial] = useState(false);
  const [image, setImage] = useState(null);
  const navigate=useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault();

    const formData = new FormData();
    formData.append("restaurant_name", restaurantName);
    formData.append("location", location);
    formData.append("old_item_name", oldItemName);
    formData.append("new_item_name", newItemName);
    formData.append("description", description);
    formData.append("price", price);
    formData.append("is_available", isAvailable);
    formData.append("discount_percentage", discountPercentage);
    formData.append("is_special", isSpecial);
    if (image) {
      formData.append("image", image); // file upload
    }

    try {
      const res = await axios.put(
        "http://localhost:5000/api/owner/menu/update",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
          withCredentials: true,
        }
      );

      alert("Menu item updated successfully!");
      navigate('/')
    } catch (err) {
      console.error(err.response?.data || err.message);
      alert("Failed to update menu item");
    }
  };

  return (
    <div className="p-6 max-w-lg mx-auto bg-white rounded-lg shadow-md">
      <h2 className="text-xl font-bold mb-4">Update Menu Item</h2>
      <form onSubmit={handleSubmit} className="space-y-3">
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
          placeholder="Old Item Name"
          className="w-full border p-2 rounded"
          value={oldItemName}
          onChange={(e) => setOldItemName(e.target.value)}
        />
        <input
          type="text"
          placeholder="New Item Name"
          className="w-full border p-2 rounded"
          value={newItemName}
          onChange={(e) => setNewItemName(e.target.value)}
        />
        <textarea
          placeholder="Description"
          className="w-full border p-2 rounded"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <input
          type="number"
          placeholder="Price"
          className="w-full border p-2 rounded"
          value={price}
          onChange={(e) => setPrice(e.target.value)}
        />
        <label className="flex items-center space-x-2">
          <input
            type="checkbox"
            checked={isAvailable}
            onChange={(e) => setIsAvailable(e.target.checked)}
          />
          <span>Available</span>
        </label>
        <input
          type="number"
          placeholder="Discount %"
          className="w-full border p-2 rounded"
          value={discountPercentage}
          onChange={(e) => setDiscountPercentage(e.target.value)}
        />
        <label className="flex items-center space-x-2">
          <input
            type="checkbox"
            checked={isSpecial}
            onChange={(e) => setIsSpecial(e.target.checked)}
          />
          <span>Special Item</span>
        </label>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setImage(e.target.files[0])}
        />
        <button
          type="submit"
          className="w-full bg-black text-white py-2 rounded hover:bg-gray-800"
        >
          Update Menu
        </button>
      </form>
    </div>
  );
}
