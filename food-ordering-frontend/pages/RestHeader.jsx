import React from "react"
import { useSelector } from "react-redux"
import { Link } from "react-router"

export default function RestHeader() {
  const counter = useSelector((state) => state.cart.count)

  return (
    <div className="flex h-20 justify-between items-center bg-gray-200 px-10">
      {/* Left Logo */}
      <div>
        <p className="text-[#ff5200] font-bold text-xl">Foodie Hub</p>
      </div>

      {/* Right Section */}
      <div className="flex items-center space-x-4">
        {/* My Orders Button */}
        <Link to="/my-orders">
          <button className="mr-5 bg-black text-white px-3 py-1.5 text-sm rounded">
            My Orders
          </button>
        </Link>

        {/* Counter + Cart */}
        <div className="flex items-center space-x-2">
          {/* Counter Box */}
          <div className="bg-green-500 text-white font-bold text-sm px-2 py-1 rounded">
            {counter}
          </div>
          {/* Cart Text */}
          <Link to="/Checkout">
            <p className="font-bold text-lg">Cart</p>
          </Link>
        </div>
      </div>
    </div>
  )
}
