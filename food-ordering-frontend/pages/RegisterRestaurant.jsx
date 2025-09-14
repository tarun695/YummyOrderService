import axios from "axios";
import React, { useState } from "react";
import { useNavigate } from "react-router"

export default function RegisterRestaurant(){

    const navigate=useNavigate()

    const [formData, setFormData] = useState({
    name: "",
    location: "",
    phone_number: "",
    email: "",
    opening_hours: "",
    delivery_time_estimate: "",
    minimum_order_amount: "",
    cuisines: "",
  });

  const [errors, setErrors] = useState({});
  const [message, setMessage] = useState("");

  const validateForm = () => {
    let newErrors = {};

    if (!formData.name || !/^[A-Za-z ]+$/.test(formData.name)) {
      newErrors.name = "Restaurant name should only contain letters and spaces.";
    }
    if (!formData.location) {
      newErrors.location = "Location is required.";
    }
    if (!formData.phone_number || !/^\d{10}$/.test(formData.phone_number)) {
      newErrors.phone_number = "Phone number must be 10 digits.";
    }
    if (formData.email && !/^[\w\.-]+@[\w\.-]+\.\w+$/.test(formData.email)) {
      newErrors.email = "Invalid email address.";
    }
    if (!formData.cuisines) {
      newErrors.cuisines = "At least one cuisine is required.";
    }

    return newErrors;
  };

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const validationErrors = validateForm();
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }
    try {
      const payload = {
        ...formData,
        cuisines: formData.cuisines.split(",").map((c) => c.trim()), // convert to array
      };

      const response = await axios.post(
        "http://localhost:5000/api/owner/restaurants",
        payload,
        { withCredentials: true }
      );

      if (response.data.restaurant?.id) {
        
        navigate(`/restaurants/${response.data.restaurant.id}/menu`);
      } else {
        setMessage(response.data.message || "Restaurant registered successfully!");
        setFormData({
          name: "",
          location: "",
          phone_number: "",
          email: "",
          opening_hours: "",
          delivery_time_estimate: "",
          minimum_order_amount: "",
          cuisines: "",
        });
      }

      
    } catch (error) {
      setMessage(error.response?.data?.error || "Something went wrong");
    }
  };

    return(
        <div className="flex justify-center mt-10">
      <div className="card w-full max-w-2xl shadow-xl bg-base-100">
        <div className="card-body">
          <h2 className="card-title text-2xl font-bold">Register a New Restaurant</h2>

          {message && (
            <div className="alert alert-info my-3">
              <span>{message}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            {/* Name */}
            <div>
              <label className="label">Restaurant Name</label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
              {errors.name && <p className="text-red-500 text-sm">{errors.name}</p>}
            </div>

            {/* Location */}
            <div>
              <label className="label">Location</label>
              <input
                type="text"
                name="location"
                value={formData.location}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
              {errors.location && <p className="text-red-500 text-sm">{errors.location}</p>}
            </div>

            {/* Phone */}
            <div>
              <label className="label">Phone Number</label>
              <input
                type="text"
                name="phone_number"
                value={formData.phone_number}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
              {errors.phone_number && <p className="text-red-500 text-sm">{errors.phone_number}</p>}
            </div>

            {/* Email */}
            <div>
              <label className="label">Email (optional)</label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
              {errors.email && <p className="text-red-500 text-sm">{errors.email}</p>}
            </div>

            {/* Opening Hours */}
            <div>
              <label className="label">Opening Hours</label>
              <input
                type="text"
                name="opening_hours"
                value={formData.opening_hours}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
            </div>

            {/* Delivery Time */}
            <div>
              <label className="label">Delivery Time Estimate (mins)</label>
              <input
                type="number"
                name="delivery_time_estimate"
                value={formData.delivery_time_estimate}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
            </div>

            {/* Min Order */}
            <div>
              <label className="label">Minimum Order Amount</label>
              <input
                type="number"
                name="minimum_order_amount"
                value={formData.minimum_order_amount}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
            </div>

            {/* Cuisines */}
            <div>
              <label className="label">Cuisines (comma separated)</label>
              <input
                type="text"
                name="cuisines"
                value={formData.cuisines}
                onChange={handleChange}
                className="input input-bordered w-full"
              />
              {errors.cuisines && <p className="text-red-500 text-sm">{errors.cuisines}</p>}
            </div>

            <div className="card-actions justify-end">
              <button className="btn btn-primary" type="submit">
                Register Restaurant
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
    
    )
}