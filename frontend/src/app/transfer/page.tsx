"use client"

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";

import Link from "next/link";

export default function Transfer() {
  const [recipientName, setRecipientName] = useState("");
  const [amount, setAmount] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [user, setUser] = useState(null);
  const router = useRouter();

  useEffect(() => {
    // Retrieve user data from local storage
    const storedUser = localStorage.getItem("user");
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    } else {
      // Redirect to login if user data is not found
      router.push("/");
    }
  }, [router]);

  const handleTransfer = async () => {
    try {
      const response = await fetch("http://localhost:8000/bank-transfer", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          sender_name: user.name,
          recipient_name: recipientName,
          amount: parseFloat(amount),
        }),
      });

      if (response.ok) {
        const data = await response.json();
        setSuccess("Transfer successful!");
        setError("");
        // Update user's balance in local storage
        localStorage.setItem("user", JSON.stringify(data.sender));
        setUser(data.sender);
        //fetch the updated balance of the recipient
        const recipientResponse = await fetch(`http://localhost:8000/users/${recipientName}`);
        const recipientData = await recipientResponse.json();
        alert(`Recipient's new balance: ${recipientData.bank_balance}`);
        

      } else {
        const errorData = await response.json();
        setError(errorData.detail || "Transfer failed");
        setSuccess("");
      }
    } catch (error) {
      setError("Failed to connect to the server.");
      setSuccess("");
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("user");
    router.push("/");
  };

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24 bg-gray-100 dark:bg-gray-900 fade-in">
      <div className="w-full max-w-md p-8 space-y-8 bg-white rounded-lg shadow-md dark:bg-gray-800">
        {user && (
          <div className="text-center">
            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
              Welcome, {user.name}!
            </h1>
            <p className="text-lg text-gray-700 dark:text-gray-300">
              Your current balance is: ${user.bank_balance.toFixed(2)}
            </p>
            <Link href="/profile" className="text-sm text-primary-600 hover:underline">
              View Profile
            </Link>
          </div>
        )}
        <h2 className="text-xl font-bold text-center text-gray-900 dark:text-white">
          Bank Transfer
        </h2>
        <div className="space-y-4">
          <div>
            <label
              htmlFor="recipientName"
              className="block mb-2 text-sm font-medium text-gray-900 dark:text-white"
            >
              Recipient's Name
            </label>
            <input
              type="text"
              id="recipientName"
              value={recipientName}
              onChange={(e) => setRecipientName(e.target.value)}
              className="bg-gray-50 border border-gray-300 text-gray-900 sm:text-sm rounded-lg focus:ring-primary-600 focus:border-primary-600 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500"
              placeholder="Enter recipient's name"
            />
          </div>
          <div>
            <label
              htmlFor="amount"
              className="block mb-2 text-sm font-medium text-gray-900 dark:text-white"
            >
              Amount
            </label>
            <input
              type="number"
              id="amount"
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
              className="bg-gray-50 border border-gray-300 text-gray-900 sm:text-sm rounded-lg focus:ring-primary-600 focus:border-primary-600 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500"
              placeholder="Enter amount to transfer"
            />
          </div>
        </div>
        {error && <p className="text-sm text-red-500">{error}</p>}
        {success && <p className="text-sm text-green-500">{success}</p>}
        <button
          onClick={handleTransfer}
          className="w-full px-4 py-2 text-white bg-primary-600 rounded-lg hover:bg-primary-700 focus:ring-4 focus:outline-none focus:ring-primary-300 font-medium"
        >
          Transfer
        </button>
        <button
          onClick={handleLogout}
          className="w-full px-4 py-2 mt-4 text-white bg-red-600 rounded-lg hover:bg-red-700 focus:ring-4 focus:outline-none focus:ring-red-300 font-medium"
        >
          Logout
        </button>
      </div>
    </main>
  );
}
