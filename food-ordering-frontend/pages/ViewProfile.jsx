import React, { useEffect, useState, useMemo } from "react";
import axios from "axios";
import { useNavigate } from "react-router";

export default function ViewProfile() {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const navigate=useNavigate()

  useEffect(() => {
    axios
      .get("http://localhost:5000/api/customer/profile", { withCredentials: true })
      .then((res) => setProfile(res.data))
      .catch(() => setError("Failed to load profile. Please log in again."))
      .finally(() => setLoading(false));
  }, []);

  const initials = useMemo(() => {
    if (!profile?.name) return "U";
    return profile.name
      .trim()
      .split(/\s+/)
      .map((p) => p[0])
      .slice(0, 2)
      .join("")
      .toUpperCase();
  }, [profile]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-600 via-purple-600 to-blue-500 flex flex-col">
      {/* Navbar */}
      <nav className="w-full bg-white/10 backdrop-blur-md shadow-md">
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
          <h1 className="text-white text-2xl md:text-3xl font-extrabold tracking-wide">
            FoodieHub
          </h1>
          <a
            href="/logout"
            className="inline-flex items-center gap-2 rounded-full px-5 py-2 text-white font-semibold bg-gradient-to-r from-fuchsia-500 to-indigo-500 hover:opacity-90 active:scale-[0.98] transition"
            aria-label="Logout"
          >
            <span>Logout</span>
          </a>
        </div>
      </nav>

      {/* Main */}
      <div className="flex-1 flex items-center justify-center p-6">
        {loading ? (
          <span className="loading loading-spinner loading-lg text-white" />
        ) : error ? (
          <div className="bg-white/90 rounded-2xl shadow-2xl p-6 text-center max-w-md w-full">
            <p className="text-red-600 font-semibold">{error}</p>
          </div>
        ) : profile ? (
          <div className="w-full max-w-xl bg-white/90 rounded-3xl shadow-2xl border border-white/20 p-8">
            {/* Avatar */}
            <div className="flex flex-col items-center gap-4">
              <div className="relative">
                {/* Gradient ring */}
                <div className="w-28 h-28 rounded-full p-[3px] bg-gradient-to-br from-indigo-500 via-fuchsia-500 to-purple-600">
                  <div className="w-full h-full rounded-full bg-white flex items-center justify-center">
                    <span className="text-3xl font-extrabold text-indigo-700">
                      {initials}
                    </span>
                  </div>
                </div>
              </div>
              <h2 className="text-3xl font-extrabold text-indigo-700 text-center">
                {profile.name}
              </h2>
              <p className="text-gray-600 text-center -mt-2">{profile.email}</p>
            </div>

            <div className="mt-6">
              <div className="divider before:bg-indigo-100 after:bg-indigo-100" />
            </div>

            {/* Details */}
            <div className="grid gap-4">
              <div className="rounded-xl bg-indigo-50 hover:bg-indigo-100 transition p-4">
                <span className="font-semibold text-indigo-700">🆔 User ID: </span>
                <span className="text-gray-800">{profile.id}</span>
              </div>
              <div className="rounded-xl bg-indigo-50 hover:bg-indigo-100 transition p-4">
                <span className="font-semibold text-indigo-700">📞 Phone: </span>
                <span className="text-gray-800">{profile.phone}</span>
              </div>
            </div>

            {/* Actions */}
            <div className="mt-8 flex justify-center">
              
              <button onClick={() => navigate("/editprofile")} className="rounded-full px-6 py-2 font-semibold text-white bg-indigo-600 hover:bg-indigo-700 active:scale-[0.98] shadow-md transition">
                Edit Profile
              </button>
            </div>
          </div>
        ) : (
          <p className="text-white/90 text-lg">Profile not found.</p>
        )}
      </div>
    </div>
  );
}
