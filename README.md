# 🛒 Playwright E2E Automation – AutomationExercise

A **real-world End‑to‑End automation project** built with **Playwright (Python)** that simulates a complete user shopping journey on [automationexercise.com].

From **logging in**, to **adding products to the cart**, **checking out**, and **placing an order**, this project focuses on **clean structure, reliability, and realistic user flows** — exactly what recruiters love to see 👀✨

---

## 🚀 What This Project Does

This automation script covers a full e‑commerce flow:

* 🔐 Login (manual credentials or built‑in test user)
* 🛍️ Browse products
* 🎲 Add a **random product** *or* a product by **name**
* 🛒 View cart & calculate total price
* 💳 Complete checkout & payment
* ✅ Confirm successful order placement

It also handles:

* 🧠 Smart waits (`networkidle`)
* ❌ Invalid login handling
* 🪟 Random pop‑up/modal closing
* 📸 Screenshot on test failure

---

## 🧠 Why This Project Is Special

✔ Uses **modular async functions** (real E2E structure)
✔ Robust modal‑handling helper
✔ Interactive CLI choices (dynamic test paths)
✔ Clean Playwright locators (data‑qa, roles, text)
✔ GitHub‑ready & recruiter‑friendly

This isn’t a "toy script" — it’s a **mini automation framework**.

---

## 🧩 Project Structure

```text
.
├── test_e2e_place_order.py  # Main Playwright E2E test
├── test_signup_delete.py    # User lifecycle testing (Signup - delete account)
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
├── .gitignore               # Ignored files
└── test_case_failure.png    # Screenshot (generated on failure)
```

---

## ⚙️ Tech Stack

* **Python 3.10+**
* **Playwright (async API)**
* **AsyncIO**

---

## 📸 Failure Handling

If the test fails at any point:

* A screenshot is automatically saved as:

```text
test_case_failure.png
```

This helps with fast debugging and reporting.

---

## 🧪 Target Website

🔗 [https://automationexercise.com](https://automationexercise.com)

> Public demo site used for automation practice.

---

## 🙌 Author

Built by **Bigoal Shereen**
Automation | QA | Playwright | Python