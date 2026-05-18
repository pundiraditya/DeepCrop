# 🌿 DeepCrop — AI Powered Plant Disease Detection

> **Version:** 0.1.0  
> **Framework:** Next.js 14.2.3 (App Router)  
> **AI Model:** OpenAI GPT-4o Vision  
> **Database:** MongoDB Atlas  
> **UI Library:** Shadcn/ui (New York style)

---

## 📋 Table of Contents

1. [Project Overview](#-project-overview)
2. [Tech Stack](#-tech-stack)
3. [Folder Structure](#-folder-structure)
4. [Architecture & Flow](#-architecture--flow)
5. [Pages & Features](#-pages--features)
6. [API Endpoints](#-api-endpoints)
7. [Database Schema](#-database-schema)
8. [Environment Variables](#-environment-variables)
9. [Local Setup (Installation)](#-local-setup-installation)
10. [Vercel Deployment Guide](#-vercel-deployment-guide)
11. [Testing](#-testing)
12. [Key Dependencies](#-key-dependencies)
13. [Security Notes](#-security-notes)
14. [Troubleshooting / FAQ](#-troubleshooting--faq)

---

## 🌱 Project Overview

**DeepCrop** is a full-stack web application that uses **OpenAI's GPT-4o Vision AI** to detect diseases in plant leaves. Users can:

- **Register / Login** with email and password (JWT-based authentication)
- **Upload a plant leaf photo** (JPEG, PNG, or WebP — max 10MB)
- **AI validates** whether the uploaded image actually contains a plant leaf (Step 1)
- **AI detects disease** and provides a structured report including disease name, cause, treatment, and prevention (Step 2)
- **Save scan results** to MongoDB for future reference
- **View scan history** — all past scan results in one place
- **Delete scans** individually or clear entire history

---

## 🛠 Tech Stack

| Category        | Technology                                        |
| --------------- | ------------------------------------------------- |
| **Frontend**    | Next.js 14 (React 18), App Router                 |
| **Styling**     | Tailwind CSS 3.4 + Tailwind Animate               |
| **UI Library**  | Shadcn/ui (New York style, 48 components)         |
| **Icons**       | Lucide React                                      |
| **Backend**     | Next.js API Routes (Catch-All `[[...path]]`)      |
| **Database**    | MongoDB Atlas (via `mongodb` driver v6)           |
| **AI/ML**       | OpenAI GPT-4o Vision API                          |
| **Auth**        | JWT (jsonwebtoken) + bcryptjs password hashing    |
| **ID Generation** | UUID v4                                         |
| **Charts**      | Recharts (available, not actively used yet)       |
| **Font**        | Inter (Google Font)                               |
| **Package Mgr** | Yarn 1.22                                        |

---

## 📁 Folder Structure

```
deepcrop-main/
├── .emergent/                    # Cloud IDE config (safe to delete for local/Vercel)
│   └── emergent.yml
├── .env                          # Environment variables (NEVER commit to Git!)
├── .gitignore                    # Git ignore rules
├── package.json                  # Dependencies & scripts
├── next.config.js                # Next.js configuration
├── tailwind.config.js            # Tailwind CSS configuration
├── postcss.config.js             # PostCSS config (for Tailwind)
├── jsconfig.json                 # Path aliases (@/ mapping)
├── components.json               # Shadcn/ui configuration
│
├── app/                          # ✅ Next.js App Router (main source)
│   ├── layout.js                 #    Root layout (HTML shell, Inter font, metadata)
│   ├── page.js                   #    Landing/Home page (auth modal, hero, features)
│   ├── globals.css               #    Global CSS + Tailwind + CSS variables
│   ├── detect/
│   │   └── page.js               #    Plant disease detection page (upload + AI analysis)
│   ├── history/
│   │   └── page.js               #    Scan history page (list, delete, clear)
│   └── api/
│       └── [[...path]]/
│           └── route.js          #    ALL backend API routes (catch-all handler)
│
├── components/
│   └── ui/                       # Shadcn/ui components (48 components)
│       ├── button.jsx
│       ├── badge.jsx
│       ├── card.jsx
│       ├── dialog.jsx
│       ├── input.jsx
│       ├── label.jsx
│       ├── progress.jsx
│       ├── toast.jsx
│       ├── ... (44 more)
│       └── tooltip.jsx
│
├── hooks/                        # Custom React hooks
│   ├── use-mobile.jsx            #    Mobile device detection hook
│   └── use-toast.js              #    Toast notification hook
│
├── lib/
│   └── utils.js                  #    Utility function: cn() (clsx + tailwind-merge)
│
├── memory/                       # Reserved directory (currently empty)
│   └── .gitkeep
│
├── tests/                        # Test directory
│   └── __init__.py
│
├── test_reports/                 # Test report storage
│   └── pytest/
│
│── # Python test files (standalone tests)
├── auth_test.py                  # Auth endpoint tests
├── backend_test.py               # Backend API tests
├── test_no_image.py              # No-image edge case tests
├── test_openai.py                # OpenAI integration tests
├── test_single.py                # Single prediction test
├── test_synthetic.py             # Synthetic data tests
├── create_leaf.py                # Utility: create test leaf images
│
│── # Test images
├── clear_leaf.jpg                # Sample healthy leaf image
├── diseased_leaf.jpg             # Sample diseased leaf image
├── leaf_sample.jpg               # Sample leaf image
├── plant_leaf.jpg                # Sample plant leaf image
│
├── image_testing.md              # Image testing documentation
└── test_result.md                # Test results documentation
```

---

## 🏗 Architecture & Flow

### Application Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER (Browser)                          │
│                                                                │
│  1. Visit Landing Page (/)                                     │
│  2. Register/Login → JWT Token stored in localStorage          │
│  3. Navigate to /detect                                        │
│  4. Upload leaf image                                          │
│  5. Click "Detect Disease"                                     │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Next.js API Route                            │
│              app/api/[[...path]]/route.js                       │
│                                                                │
│  POST /api/predict                                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ STEP 1: Leaf Validation                                  │  │
│  │   → Send image to GPT-4o with VALIDATION_PROMPT          │  │
│  │   → Response: VALID_LEAF or INVALID_IMAGE                │  │
│  │   → If INVALID → return 422 error                        │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │ (if VALID_LEAF)                       │
│  ┌──────────────────────▼───────────────────────────────────┐  │
│  │ STEP 2: Disease Detection                                │  │
│  │   → Send image to GPT-4o with DETECTION_PROMPT           │  │
│  │   → Response: JSON {label, confidence, cause,            │  │
│  │                      treatment, prevention}               │  │
│  └──────────────────────┬───────────────────────────────────┘  │
│                         │                                      │
│                         ▼                                      │
│              Return structured result to frontend              │
└─────────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     MongoDB Atlas                              │
│                                                                │
│  Database: deepcrop                                            │
│  Collections:                                                  │
│    ├── users          → User accounts (id, fullName, email,    │
│    │                     password hash, createdAt, avatar)      │
│    └── scan_history   → Saved scan results (id, result,        │
│                         imageName, imageSize, userId, createdAt)│
└─────────────────────────────────────────────────────────────────┘
```

### Authentication Flow

```
Registration:
  Client → POST /api/register (fullName, email, password, confirmPassword)
  Server → Validate → Hash password (bcrypt, 12 rounds) → Save to MongoDB
         → Generate JWT token (7 days expiry)
         → Return {token, user}
  Client → Store token + user in localStorage

Login:
  Client → POST /api/login (email, password)
  Server → Find user by email → Compare password with bcrypt
         → Generate JWT token → Return {token, user}
  Client → Store token + user in localStorage

Protected Requests:
  Client → Send header: Authorization: Bearer <token>
  Server → Verify JWT → Extract userId → Find user in MongoDB
```

---

## 📄 Pages & Features

### 1. Landing Page — `/` (`app/page.js`)

| Feature           | Description                                           |
| ----------------- | ----------------------------------------------------- |
| **Navbar**        | Logo, History button, Login/Signup or User Avatar + Logout |
| **Auth Modal**    | Dual-mode modal (Login ↔ Register) with animations    |
| **Hero Section**  | Full-width background image, headline, CTA buttons    |
| **Stats**         | 50+ Diseases, GPT-4o Model, 2-Step Validation          |
| **Features Grid** | 4 cards: AI Detection, Dual Validation, Instant Results, Scan History |
| **How It Works**  | 4-step process with numbered circles                  |
| **Detectable Conditions** | Badge list of disease types               |
| **CTA Section**   | Call-to-action with prominent button                  |
| **Footer**        | Logo + copyright                                      |

### 2. Disease Detection Page — `/detect` (`app/detect/page.js`)

| Feature             | Description                                        |
| ------------------- | -------------------------------------------------- |
| **Image Upload**    | Drag & drop zone, file picker (JPEG/PNG/WebP, 10MB max) |
| **Image Preview**   | Shows uploaded image with file name, size, remove button |
| **Detect Button**   | Triggers AI analysis (POST /api/predict)           |
| **Loading State**   | Animated spinner with step-by-step status messages |
| **Results Card**    | Disease name, confidence bar, cause/treatment/prevention |
| **Healthy State**   | Green card with maintenance tips                   |
| **Error State**     | Red card with error message and retry button       |
| **Save Result**     | Save scan to history (POST /api/save-result)       |
| **New Scan**        | Reset and upload a new image                       |

### 3. Scan History Page — `/history` (`app/history/page.js`)

| Feature           | Description                                          |
| ----------------- | ---------------------------------------------------- |
| **History List**  | Card list of saved scans with disease label, confidence, date |
| **Delete Single** | Trash icon on each card to delete individual scan    |
| **Clear All**     | Button to delete all history with confirmation       |
| **Refresh**       | Manual refresh button                                |
| **New Scan Link** | Navigate back to detection page                      |
| **Empty State**   | Friendly message when no scans exist                 |

---

## 🔌 API Endpoints

All API routes are defined in: `app/api/[[...path]]/route.js`

### Authentication APIs

| Method | Endpoint          | Auth Required | Description                          |
| ------ | ----------------- | ------------- | ------------------------------------ |
| POST   | `/api/register`   | ❌            | Create new user account              |
| POST   | `/api/login`      | ❌            | Login with email + password          |
| GET    | `/api/me`         | ✅ Bearer     | Get current user profile             |

### Plant Disease APIs

| Method | Endpoint            | Auth Required | Description                          |
| ------ | ------------------- | ------------- | ------------------------------------ |
| POST   | `/api/predict`      | ❌            | Upload image → validate → detect disease |
| POST   | `/api/save-result`  | ❌ (Optional) | Save scan result to history          |
| GET    | `/api/history`      | ❌ (Optional) | Get scan history (filtered by user if auth) |
| DELETE | `/api/history`      | ❌            | Delete all history                   |
| DELETE | `/api/history?id=X` | ❌            | Delete specific scan by ID           |

### Utility APIs

| Method | Endpoint       | Auth Required | Description            |
| ------ | -------------- | ------------- | ---------------------- |
| GET    | `/api/health`  | ❌            | Health check endpoint  |

### Request/Response Examples

#### POST `/api/predict`
```
Request: FormData { image: File }

Success Response (200):
{
  "success": true,
  "valid": true,
  "result": {
    "label": "Powdery Mildew",
    "confidence": "High",
    "cause": "Fungal infection caused by...",
    "treatment": "Apply fungicide...",
    "prevention": "Ensure proper air circulation..."
  },
  "imageSize": 132813,
  "detectedAt": "2026-04-07T11:30:00.000Z"
}

Invalid Image Response (422):
{
  "success": false,
  "valid": false,
  "error": "Please upload a valid plant leaf image."
}
```

#### POST `/api/register`
```
Request Body:
{
  "fullName": "Dilip Kumar",
  "email": "dilip@example.com",
  "password": "password123",
  "confirmPassword": "password123"
}

Success Response (201):
{
  "success": true,
  "token": "eyJhbGciOi...",
  "user": {
    "id": "uuid-v4-string",
    "fullName": "Dilip Kumar",
    "email": "dilip@example.com",
    "createdAt": "2026-04-07T...",
    "avatar": "https://api.dicebear.com/7.x/initials/svg?seed=Dilip%20Kumar"
  }
}
```

---

## 🗃 Database Schema

### Database: `deepcrop`

#### Collection: `users`
| Field       | Type     | Description                              |
| ----------- | -------- | ---------------------------------------- |
| `id`        | String   | UUID v4 (primary identifier)             |
| `fullName`  | String   | User's full name                         |
| `email`     | String   | User's email (lowercase, unique)         |
| `password`  | String   | bcrypt hashed password (12 salt rounds)  |
| `createdAt` | String   | ISO 8601 timestamp                       |
| `avatar`    | String   | DiceBear generated avatar URL            |

#### Collection: `scan_history`
| Field       | Type     | Description                               |
| ----------- | -------- | ----------------------------------------- |
| `id`        | String   | UUID v4 (primary identifier)              |
| `result`    | Object   | `{label, confidence, cause, treatment, prevention}` |
| `imageName` | String   | Original uploaded filename                |
| `imageSize` | Number   | File size in bytes                        |
| `userId`    | String   | User ID (nullable if unauthenticated)     |
| `createdAt` | String   | ISO 8601 timestamp                        |

---

## 🔐 Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# MongoDB Connection URL
MONGO_URL=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/deepcrop?retryWrites=true&w=majority

# Database Name
DB_NAME=deepcrop

# Base URL (update for deployment)
NEXT_PUBLIC_BASE_URL=https://deepcrop.vercel.app

# CORS Origins
CORS_ORIGINS=*

# OpenAI API Key (required for AI detection)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxx

# JWT Secret (use a strong random string in production!)
JWT_SECRET=your_strong_random_secret_here
```

> ⚠️ **IMPORTANT:** Never commit your `.env` file to Git. It contains secrets like API keys and database passwords. The `.gitignore` file already excludes it.

---

## 🚀 Local Setup (Installation)

### Prerequisites
- **Node.js** 18 or higher
- **Yarn** (recommended) or npm
- **MongoDB Atlas** account (free tier works)
- **OpenAI API Key** with GPT-4o access

### Steps

```bash
# 1. Clone or download the project
cd deepcrop-main

# 2. Install dependencies
yarn install
# OR
npm install

# 3. Create .env file (see Environment Variables section above)
# Copy and fill in your actual values

# 4. Run development server
yarn dev
# OR
npm run dev

# 5. Open in browser
# Visit: http://localhost:3000
```

### Available Scripts

| Script              | Command           | Description                                    |
| ------------------- | ----------------- | ---------------------------------------------- |
| `dev`               | `yarn dev`        | Start dev server (port 3000, 512MB memory limit) |
| `dev:no-reload`     | `yarn dev:no-reload` | Dev server without hot reload            |
| `build`             | `yarn build`      | Create production build                        |
| `start`             | `yarn start`      | Start production server                        |

---

## ☁️ Vercel Deployment Guide

### Method 1: GitHub + Vercel (Recommended)

#### Step 1: Push to GitHub
```bash
# Initialize Git (if not already)
git init
git add .
git commit -m "Initial commit"

# Create a GitHub repository, then:
git remote add origin https://github.com/<your-username>/deepcrop.git
git branch -M main
git push -u origin main
```

#### Step 2: Connect to Vercel
1. Go to [vercel.com](https://vercel.com) and login with your GitHub account
2. Click **"Add New..." → "Project"**
3. Find your `deepcrop` repository and click **"Import"**

#### Step 3: Configure Environment Variables
In the Vercel project setup screen, add these environment variables:

| Variable               | Value                              |
| ---------------------- | ---------------------------------- |
| `MONGO_URL`            | Your MongoDB Atlas connection string |
| `DB_NAME`              | `deepcrop`                         |
| `NEXT_PUBLIC_BASE_URL` | `https://your-project.vercel.app`  |
| `CORS_ORIGINS`         | `*`                                |
| `OPENAI_API_KEY`       | Your OpenAI API key                |
| `JWT_SECRET`           | A strong random string             |

#### Step 4: Deploy
- Click **"Deploy"** button
- Wait 2-3 minutes for build to complete
- Your app will be live at `https://your-project.vercel.app`

#### Step 5: Update Base URL
After deployment, update the `NEXT_PUBLIC_BASE_URL` in Vercel environment variables to match your actual Vercel URL, then redeploy.

### Method 2: Vercel CLI

```bash
# 1. Install Vercel CLI globally
npm i -g vercel

# 2. Login to Vercel
vercel login

# 3. Deploy (from project root)
cd deepcrop-main
vercel

# 4. Follow the prompts (press Enter for defaults)

# 5. For production deployment
vercel --prod
```

> 💡 Remember to add your environment variables through the Vercel Dashboard → Project Settings → Environment Variables.

### Files Safe to Delete Before Deployment

These files are not needed for production and can be removed:

| File/Folder          | Reason                                     |
| -------------------- | ------------------------------------------ |
| `.emergent/`         | Cloud IDE config, not used by Vercel       |
| `auth_test.py`       | Python test files                          |
| `backend_test.py`    | Python test files                          |
| `test_*.py`          | Python test files                          |
| `create_leaf.py`     | Test utility script                        |
| `tests/`             | Python test directory                      |
| `test_reports/`      | Test reports                               |
| `*.jpg` (root level) | Sample test images                         |
| `image_testing.md`   | Testing documentation                      |
| `test_result.md`     | Test results                               |
| `memory/`            | Empty directory                            |

---

## 🧪 Testing

The project includes Python-based test files for API endpoint testing:

| Test File            | Purpose                                    |
| -------------------- | ------------------------------------------ |
| `auth_test.py`       | Tests registration, login, and JWT auth    |
| `backend_test.py`    | Tests all backend API endpoints            |
| `test_no_image.py`   | Tests predict endpoint without image       |
| `test_openai.py`     | Tests OpenAI API integration               |
| `test_single.py`     | Single prediction test                     |
| `test_synthetic.py`  | Tests with synthetic/generated images      |

### Running Tests
```bash
# Make sure the dev server is running first
yarn dev

# In a separate terminal, run Python tests
python auth_test.py
python backend_test.py
```

---

## 📦 Key Dependencies

### Production Dependencies
| Package                | Purpose                                |
| ---------------------- | -------------------------------------- |
| `next` (14.2.3)        | React framework (App Router)           |
| `react` (18)           | UI library                             |
| `mongodb` (6.6.0)      | MongoDB driver                         |
| `openai` (4.67.0)      | OpenAI GPT-4o API client               |
| `bcryptjs` (2.4.3)     | Password hashing                       |
| `jsonwebtoken` (9.0.2) | JWT authentication                     |
| `uuid` (9.0.1)         | Unique ID generation                   |
| `zod` (3.25.67)        | Schema validation                      |
| `axios` (1.10.0)       | HTTP client                            |
| `lucide-react`         | Icon library                           |
| `recharts`             | Charting library                       |
| `sonner`               | Toast notification library             |
| `@radix-ui/*`          | Shadcn/ui primitives (headless UI)     |
| `tailwind-merge`       | Merges Tailwind classes intelligently   |
| `class-variance-authority` | Component variant management       |

### Dev Dependencies
| Package          | Purpose                  |
| ---------------- | ------------------------ |
| `tailwindcss`    | Utility-first CSS        |
| `autoprefixer`   | CSS vendor prefixes      |
| `postcss`        | CSS processing           |

---

## 🔒 Security Notes

1. **Passwords** are hashed using **bcrypt** with **12 salt rounds** before storing in MongoDB.
2. **JWT tokens** expire after **7 days**. Change `JWT_EXPIRY` in `route.js` if needed.
3. **JWT_SECRET** should be a strong, random string in production. Avoid the fallback default.
4. **OpenAI API Key** — Keep it secret. Never expose it to the frontend (it's only used in server-side API routes).
5. **MongoDB connection** uses a cached client to avoid creating new connections on every request (serverless-friendly).
6. **File uploads** are validated for:
   - Allowed types: JPEG, PNG, WebP only
   - Maximum size: 10MB
7. **CORS** is set to `*` (allow all origins). Restrict this in production if needed.
8. **Email uniqueness** is enforced during registration (case-insensitive).

---

## ❓ Troubleshooting / FAQ

### ❌ "OPENAI_API_KEY not configured"
→ Make sure your `.env` file has a valid `OPENAI_API_KEY`. Restart the dev server after adding it.

### ❌ "Failed to connect to MongoDB"
→ Check your `MONGO_URL` in `.env`. Make sure your IP is whitelisted in MongoDB Atlas (Network Access → Add `0.0.0.0/0` for development).

### ❌ "Invalid file type" error
→ Only JPEG, PNG, and WebP images are accepted. Convert your image to one of these formats.

### ❌ "Please upload a valid plant leaf image"
→ The AI validation detected that your image doesn't contain a clear plant leaf. Try uploading a clearer, well-lit photo of a plant leaf.

### ❌ Build fails on Vercel
→ Check that all environment variables are set in Vercel Dashboard. The `OPENAI_API_KEY` and `MONGO_URL` are required.

### ❌ "Module not found" errors
→ Run `yarn install` or `npm install` to install all dependencies. Make sure `node_modules` exists.

### ❌ Windows-specific: `NODE_OPTIONS` error 
→ On Windows, the `dev` script uses `NODE_OPTIONS='--max-old-space-size=512'` which may not work. Use:
```bash
# Option 1: Use the alternate script
yarn dev:no-reload

# Option 2: Or use cross-env
npx cross-env NODE_OPTIONS="--max-old-space-size=512" next dev --port 3000
```

---

## 📝 Next.js Configuration Highlights

The `next.config.js` includes:

- **Standalone output** — Optimized for Docker/serverless deployment
- **Unoptimized images** — Disabled Next.js image optimization (uses raw images)
- **MongoDB external package** — Configured for server components
- **Custom headers** — CORS, iframe allowance, CSP configured for all routes
- **Webpack polling** — File watching with 2-second polling interval (for dev stability)

---

## 📞 Support

If you face any issues or have questions about this project, review the code in the `app/api/[[...path]]/route.js` file which contains all the backend logic in a single file for simplicity.

---

*Documentation generated on April 7, 2026*
