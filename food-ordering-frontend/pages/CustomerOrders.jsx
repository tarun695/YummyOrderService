import React, { useEffect, useState } from "react"
import axios from "axios"

export default function CustomerOrders() {
  const [orders, setOrders] = useState([])
  const [loading, setLoading] = useState(true)
  const [search, setSearch] = useState("")

  useEffect(() => {
    const fetchOrders = async () => {
      try {
        const res = await axios.get("http://localhost:5000/api/customer/orders", {
          withCredentials: true,
        })
        setOrders(res.data.orders || [])
      } catch (error) {
        console.error("Failed to fetch orders", error)
      } finally {
        setLoading(false)
      }
    }
    fetchOrders()
  }, [])

  const getStatusColor = (status) => {
    switch (status) {
      case "Pending":
        return "badge-warning"
      case "Accepted":
        return "badge-info"
      case "Completed":
        return "badge-success"
      case "Cancelled":
        return "badge-error"
      default:
        return "badge-ghost"
    }
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <span className="loading loading-spinner loading-lg text-primary"></span>
      </div>
    )
  }

  // Filter orders based on restaurant name
  const filteredOrders = orders.filter((order) =>
    order.restaurant.name.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <div className="container mx-auto mt-10 px-6">
      <h1 className="text-4xl font-extrabold mb-8 text-center text-primary">
        My Orders
      </h1>

      {/* Search Bar */}
      <div className="mb-8 flex justify-center">
        <input
          type="text"
          placeholder="🔍 Search by restaurant name..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="input input-bordered w-full md:w-1/2 rounded-2xl shadow-md"
        />
      </div>

      {filteredOrders.length === 0 ? (
        <div className="flex flex-col items-center">
          <p className="text-gray-600 text-lg">
            {search
              ? `No orders found for "${search}".`
              : "You have not placed any orders yet."}
          </p>
        </div>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredOrders.map((order) => (
            <div
              key={order.order_id}
              className="card bg-base-100 shadow-xl hover:shadow-2xl transition-all border border-gray-100"
            >
              <div className="card-body">
                {/* Header */}
                <div className="flex justify-between items-start mb-2">
                  <h2 className="card-title text-lg font-semibold">
                    {order.restaurant.name}
                  </h2>
                  <span className={`badge ${getStatusColor(order.status)}`}>
                    {order.status}
                  </span>
                </div>
                <p className="text-sm text-gray-500 mb-2">
                  📍 {order.restaurant.location}
                </p>

                {/* Items */}
                <div className="mb-3">
                  <h3 className="font-semibold mb-1">Items Ordered:</h3>
                  <ul className="space-y-1 text-gray-700 text-sm">
                    {order.items.map((item, idx) => (
                      <li
                        key={idx}
                        className="flex justify-between border-b pb-1 last:border-none"
                      >
                        <span>
                          {item.item_name} × {item.quantity}
                        </span>
                        <span className="font-medium">₹{item.price}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                {/* Footer */}
                <div className="card-actions justify-between items-center border-t pt-3 mt-2">
                  <p className="text-lg font-bold text-primary">
                    Total: ₹
                    {order.items.reduce(
                      (acc, item) => acc + item.quantity * item.price,
                      0
                    )}
                  </p>
                  <p className="text-xs text-gray-500">
                    Order #{order.order_id}
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
