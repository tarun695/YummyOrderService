import React, { useState ,useEffect} from "react";
import { addItem, incrementItem, decrementItem } from "../src/Redux/Cartslice";
import { useDispatch } from "react-redux";
import { useNavigate } from "react-router";
import axios from "axios";



export default function FoodItem({ item }) {
  const [count, setCount] = useState(0);
  const [dietary, setDietary] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [favorite, setFavorite] = useState(false);

  const dispatch = useDispatch();
  const navigate = useNavigate();

   

  const dietaryOptions = [
    "Vegan",
    "Gluten Free",
    "High Protein",
    "Low Carb",
    "Keto",
    "Vegetarian",
    "Dairy Free"
  ];

  // Cart handlers
  const handleAdd = () => {
    setCount(1);
    dispatch(addItem(item));
  };

  const handleIncrement = () => {
    setCount(count + 1);
    dispatch(incrementItem(item));
  };

  const handleDecrement = () => {
    setCount(count - 1);
    dispatch(decrementItem(item));
  };

  // Add to favorites handler (heart button)
  const handleAddToFavorites = async () => {
    if (!dietary) {
      setError("Please select a dietary restriction");
      return;
    }

    try {
      const res = await axios.post(
        `http://localhost:5000/api/customer/favorites/menu_item`,
        {
          menu_item_id: item.id,
          dietary_restriction: dietary
        },
        { withCredentials: true }
      );

      setMessage(res.data.message || "Added to favorites successfully");
      setError("");
      setFavorite(true); // heart filled
    } catch (err) {
      setError(err.response?.data?.error || "Something went wrong");
    }
  };

  return (
    <>
      <div className="flex justify-between items-start p-6 bg-white rounded-lg shadow hover:shadow-md transition">
        {/* Left Section: Item Details */}
        <div className="flex-1 pr-6">
          <p className="font-semibold text-lg">{item.item_name}</p>
          <p className="font-light text-gray-600 text-sm">{item.description}</p>
          <p className="text-green-600 font-bold mt-2">₹{item.price}</p>

          {/* Badges */}
          <div className="flex gap-2 mt-2">
            {item.discount_percentage > 0 && (
              <span className="badge badge-warning badge-sm">{item.discount_percentage}% OFF</span>
            )}
            {item.is_special && <span className="badge badge-error badge-sm">Today’s Special</span>}
            {item.mostly_ordered && <span className="badge badge-success badge-sm">Best Seller</span>}
          </div>

          {/* Dietary restriction dropdown */}
          <select
            value={dietary}
            onChange={(e) => setDietary(e.target.value)}
            className="mt-2 border border-gray-300 rounded px-2 py-1 text-sm"
          >
            <option value="">Select Dietary Restriction</option>
            {dietaryOptions.map((d) => (
              <option key={d} value={d}>
                {d}
              </option>
            ))}
          </select>

          {/* Messages */}
          {message && <p className="text-green-600 mt-2 text-sm">{message}</p>}
          {error && <p className="text-red-600 mt-2 text-sm">{error}</p>}

          {/* Give Review Button */}
          <button
            className="ml-2 mt-2 text-white font-bold px-2 py-1 text-sm bg-black border border-black rounded hover:bg-gray-800 transition"
            onClick={() => navigate(`/menuitemreview/${item.id}`, { state: { item } })}
          >
            Give Review
          </button>
        </div>

        {/* Right Section: Image + Add to Cart + Heart */}
        <div className="w-36 relative flex flex-col items-center">
          <img
            className="w-full h-28 object-cover rounded-md cursor-pointer"
            src={item.image_url || "https://via.placeholder.com/150"}
            alt={item.item_name}
            onClick={() => navigate(`/viewreview/${item.id}`, { state: { item } })}
          />

          {/* Heart icon for favorites */}
          <button
            onClick={handleAddToFavorites}
            className={`absolute -bottom-8 right-2 text-xl transition-colors ${favorite ? 'text-red-500' : 'text-gray-400 hover:text-red-500'}`}
          >
            ❤️
          </button>


          {count === 0 ? (
            <button
              className="absolute left-1/2 -translate-x-1/2 bottom-1 text-green-600 font-bold px-3 py-0.5 bg-white border border-green-600 rounded hover:bg-green-50 text-sm"
              onClick={handleAdd}
            >
              ADD
            </button>
          ) : (
            <div className="absolute left-1/2 -translate-x-1/2 bottom-1 flex items-center bg-white border rounded text-sm">
              <button
                onClick={handleDecrement}
                className="px-2 py-0.5 bg-gray-100 rounded-l hover:bg-gray-200"
              >
                -
              </button>
              <span className="px-2 font-semibold">{count}</span>
              <button
                onClick={handleIncrement}
                className="px-2 py-0.5 bg-gray-100 rounded-r hover:bg-gray-200"
              >
                +
              </button>
            </div>
          )}
        </div>
      </div>
      <hr className="my-4" />
    </>
  );
}
