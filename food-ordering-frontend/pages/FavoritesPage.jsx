import React,{ useEffect, useState } from "react";
import axios from "axios";

export default function FavoritesPage() {
  const [favRestaurants, setFavRestaurants] = useState([]);
  const [favMenuItems, setFavMenuItems] = useState([]);
  const [dietaryMenuItems, setDietaryMenuItems] = useState([]);

  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [resRestaurants, resMenuItems, resDietary] = await Promise.all([
          axios.get("http://localhost:5000/api/customer/favrestaurants", { withCredentials: true }),
          axios.get("http://localhost:5000/api/customer/favmenu_items", { withCredentials: true }),
          axios.get("http://localhost:5000/api/customer/favdietary_items", { withCredentials: true }) // example: dietary_id = 1
        ]);

        setFavRestaurants(resRestaurants.data.favorite_restaurants || []);
        setFavMenuItems(resMenuItems.data.favorite_menu_items || []);
        setDietaryMenuItems(resDietary.data.menu_items || []);
      } catch (err) {
        console.error("Error fetching data:", err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <span className="loading loading-spinner loading-lg"></span>
      </div>
    );
  }

  return (
    <div className="p-6 space-y-10">
      {/* Favorite Restaurants */}
      <section>
        <h2 className="text-xl font-bold mb-4">🍴 Favorite Restaurants</h2>
        {favRestaurants.length === 0 ? (
          <p className="text-gray-500">No favorite restaurants yet.</p>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {favRestaurants.map((rest) => (
              <div key={rest.id} className="card bg-base-100 shadow-md p-4">
                <h3 className="font-semibold">{rest.restaurant_name}</h3>
                <p className="text-sm text-gray-500">{rest.location}</p>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Favorite Menu Items */}
      <section>
        <h2 className="text-xl font-bold mb-4">❤️ Favorite Menu Items</h2>
        {favMenuItems.length === 0 ? (
          <p className="text-gray-500">No favorite menu items yet.</p>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {favMenuItems.map((item) => (
              <div key={item.id} className="card bg-base-100 shadow-md p-4">
                <h3 className="font-semibold">{item.item_name}</h3>
                <p className="text-sm text-gray-500">{item.description}</p>
                <p className="font-bold mt-2">₹{item.price}</p>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Menu Items by Dietary Restriction */}
      <section>
        <h2 className="text-xl font-bold mb-4">🥗 Menu Items (Dietary Restriction)</h2>
        {dietaryMenuItems.length === 0 ? (
          <p className="text-gray-500">No menu items found for this restriction.</p>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {dietaryMenuItems.map((item) => (
              <div key={item.id} className="card bg-base-100 shadow-md p-4">
                <h3 className="font-semibold">{item.item_name}</h3>
                <p className="text-sm text-gray-500">{item.description}</p>
                <p className="font-bold mt-2">₹{item.price}</p>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
