import React, { useEffect, useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router";

export default function MyOrders() {
  const [orders, setOrders] = useState([]);
  const [selectedStatus, setSelectedStatus] = useState({});
  const [saving, setSaving] = useState({});
  const navigate = useNavigate();

  useEffect(() => {
    const fetchOrders = async () => {
      try {
        const res = await axios.get("http://localhost:5000/api/owner/orders", {
          withCredentials: true,
        });
        setOrders(res.data.orders || []);

        // initialize selectedStatus from API
        const statusMap = {};
        (res.data.orders || []).forEach((o) => {
          statusMap[o.order_id] = o.status;
        });
        setSelectedStatus(statusMap);
      } catch (error) {
        console.error("Failed to fetch orders", error);
      }
    };
    fetchOrders();
  }, []);

  const handleSelectChange = (orderId, value) => {
    // only update local dropdown value
    setSelectedStatus((prev) => ({ ...prev, [orderId]: value }));
  };

  const handleStatusUpdate = async (orderId) => {
    const newStatus = selectedStatus[orderId];
    try {
      setSaving((p) => ({ ...p, [orderId]: true }));
      await axios.patch(
        `http://localhost:5000/api/owner/orders/${orderId}/status`,
        { status: newStatus },
        { withCredentials: true }
      );

      // update UI after success
      setOrders((prev) =>
        prev.map((o) =>
          o.order_id === orderId ? { ...o, status: newStatus } : o
        )
      );
    } catch (error) {
      console.error("Failed to update status", error);
      // revert to real status
      const real = orders.find((o) => o.order_id === orderId)?.status;
      setSelectedStatus((prev) => ({ ...prev, [orderId]: real || "Pending" }));
      alert(error.response?.data?.error || "Could not update status.");
    } finally {
      setSaving((p) => ({ ...p, [orderId]: false }));
    }
  };

  return (
    <div className="container mx-auto mt-10">
      <h1 className="text-2xl font-bold mb-6">My Orders</h1>

      {orders.length === 0 ? (
        <p className="text-gray-600">No orders yet.</p>
      ) : (
        <div className="space-y-6">
          {orders.map((order) => (
            <div key={order.order_id} className="card shadow-lg p-4 bg-base-100">
              <h2 className="text-xl font-semibold">Order #{order.order_id}</h2>
              <p>
                Status:{" "}
                <span className="font-medium">{order.status}</span>
              </p>
              <p>Total Amount: ₹{order.total_amount}</p>
              <p>
                Customer: {order.customer.name} ({order.customer.email})
              </p>
              <p className="font-semibold mt-2">
                Restaurant: {order.restaurant.name} ({order.restaurant.location})
              </p>

              <div className="mt-3">
                <h3 className="font-bold">Items:</h3>
                <ul className="list-disc ml-6">
                  {order.items.map((item, idx) => (
                    <li key={idx}>
                      {item.item_name} × {item.quantity} – ₹{item.price}
                    </li>
                  ))}
                </ul>
              </div>

              {/* Dropdown + Update Button */}
              <div className="mt-4 flex items-center gap-3">
                <select
                  className="select select-bordered"
                  value={selectedStatus[order.order_id] || order.status}
                  onChange={(e) =>
                    handleSelectChange(order.order_id, e.target.value)
                  }
                  disabled={saving[order.order_id]}
                >
                  <option>Pending</option>
                  <option>Preparing</option>
                  <option>Delivered</option>
                  <option>Completed</option>
                </select>

                <button
                  className="btn btn-sm bg-black text-white hover:bg-gray-800"
                  onClick={() => handleStatusUpdate(order.order_id)}
                  disabled={saving[order.order_id]}
                >
                  {saving[order.order_id] ? "Saving..." : "Update"}
                </button>
              </div>

              {/* Manage Menu Button */}
              <button
                className="btn btn-primary mt-4"
                onClick={() =>
                  navigate(`/restaurants/${order.restaurant.id}/menu`, {
                    state: { restaurant: order.restaurant },
                  })
                }
              >
                Manage Menu
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
