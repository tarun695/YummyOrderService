import { useDispatch, useSelector } from "react-redux";
import { useNavigate } from "react-router";
import {incrementItem, decrementItem,clearCart} from '../src/Redux/Cartslice'
import React from "react";
import axios from "axios";

export default function Checkout(){
    const cartItems=useSelector((state)=>state.cart.items)
    const total = cartItems.reduce((acc, item) => {
      const discountedPrice = item.price * (1 - (item.discount_percentage || 0) / 100);
      return acc + discountedPrice * item.quantity;
    }, 0);

    const navigate=useNavigate()
    const dispatch=useDispatch()

    if (cartItems.length === 0) {
        return (
        <div className="min-h-screen flex items-center justify-center bg-base-200">
            <div className="card bg-white shadow-xl p-10">
            <h2 className="text-2xl font-bold text-center text-gray-700">
                Your cart is empty 🛒
            </h2>
            <button
                className="btn btn-primary mt-6"
                onClick={() => navigate("/search")}
            >
                Browse Restaurants
            </button>
            </div>
        </div>
        );
    }

    const handlePlaceOrder = async() => {
        try{
            if (cartItems.length === 0) {
              alert("Cart is empty!");
              return;
            }

            const restaurantId = cartItems[0].restaurant_id;

            const payload = {
              restaurant_id: restaurantId,
              total: total,
              items: cartItems.map((item) => ({
                id: item.id,          
                quantity: item.quantity, 
              })),
            };

            const res = await axios.post(
              "http://localhost:5000/api/customer/orders",
              payload,
              { withCredentials: true }
            );

            if (res.status === 201) {
              alert("Order placed successfully!");
              dispatch(clearCart()); 
              navigate("/"); 
            }
        }
        catch (err) {
          alert(err.response?.data?.error || "Failed to place order");
        }
         
    };

    return (
    <div className="min-h-screen bg-base-200 p-6">
      <div className="max-w-4xl mx-auto bg-white rounded-xl shadow-lg p-8">
        <h1 className="text-3xl font-bold text-center mb-6 text-gray-800">
          Checkout 🛒
        </h1>

        <div className="overflow-x-auto">
          <table className="table w-full">
            <thead>
              <tr className="text-gray-600">
                <th>Item</th>
                <th>Price</th>
                <th>Qty</th>
                <th>Subtotal</th>
              </tr>
            </thead>
            <tbody>
              {cartItems.map((item) => (
                <tr key={item.item_name} className="hover:bg-base-100">
                  <td className="flex items-center space-x-3">
                    <img
                      src={item.image_url || "https://via.placeholder.com/80"}
                      alt={item.item_name}
                      className="w-16 h-16 rounded object-cover"
                    />
                    <span className="font-medium">{item.item_name}</span>
                  </td>
                  <td>₹{item.price}</td>
                  <td>
                    <div className="flex items-center space-x-2">
                      <button
                        className="btn btn-sm btn-outline"
                        onClick={() => dispatch(decrementItem(item))}
                      >
                        -
                      </button>
                      <span className="px-3">{item.quantity}</span>
                      <button
                        className="btn btn-sm btn-outline"
                        onClick={() => dispatch(incrementItem(item))}
                      >
                        +
                      </button>
                    </div>
                  </td>
                  <td className="font-semibold">₹{item.price * item.quantity}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Total Section */}
        <div className="flex justify-end mt-6">
          <div className="text-right">
            <h2 className="text-xl font-bold">Total: ₹{total}</h2>
            <button
              className="btn btn-primary mt-4 w-full"
              onClick={handlePlaceOrder}
            >
              Place Order 🚀
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
