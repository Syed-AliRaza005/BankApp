"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";

export default function Profile() {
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

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24 bg-gray-100 dark:bg-gray-900 fade-in">
      <div className="w-full max-w-md p-8 space-y-8 bg-white rounded-lg shadow-md dark:bg-gray-800">
        {user && (
          <div className="text-center">
            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
              {user.name}'s Profile
            </h1>
            <p className="text-lg text-gray-700 dark:text-gray-300">
              Current balance: ${user.bank_balance.toFixed(2)}
            </p>
            <p className="text-md text-gray-700 dark:text-gray-300">
              NIC: {user.nic_number}
            </p>
            <p className="text-md text-gray-700 dark:text-gray-300">
              Debit Card: {user.debit_card_number}
            </p>
          </div>
        )}
        <Link href="/transfer" className="block w-full px-4 py-2 mt-4 text-center text-white bg-primary-600 rounded-lg hover:bg-primary-700 focus:ring-4 focus:outline-none focus:ring-primary-300 font-medium">
            Back to Transfer
        </Link>
      </div>
    </main>
  );
}
