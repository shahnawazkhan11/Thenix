<p align="center">
  <img src="https://img.shields.io/badge/Django-5.1-092E20?logo=django&logoColor=white" alt="Django 5.1" />
  <img src="https://img.shields.io/badge/DRF-3.15-A30000?logo=django&logoColor=white" alt="Django REST Framework" />
  <img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Expo-SDK_52-000020?logo=expo&logoColor=white" alt="Expo SDK 52" />
  <img src="https://img.shields.io/badge/React_Native-0.76-61DAFB?logo=react&logoColor=white" alt="React Native" />
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License" />
</p>

# 🏋️ GymApp

A full-stack **fitness tracking mobile application** built with **React Native (Expo)** on the frontend and **Django REST Framework** on the backend. Track exercises, log workouts with sets & reps, record body measurements, monitor nutrition, and visualize your progress with charts — all from a clean, dark-themed mobile interface.

---

## ✨ Features

| Module | Highlights |
|---|---|
| **🔐 Authentication** | JWT-based auth (SimpleJWT) with signup, signin, email verification, password reset, token refresh & blacklisting |
| **💪 Exercises** | Browse a library of exercises filterable by body part, equipment, difficulty & tags. Full CRUD support |
| **📋 Workout Templates** | Create reusable workout templates with multiple exercises. Start sessions from templates |
| **🏃 Workout Sessions** | Log workout sessions with individual sets (kg × reps per exercise). Mark sessions as completed |
| **📏 Body Measurements** | Track 16 body measurements (neck, shoulders, biceps, triceps, forearms, abs, waist, hips, calves, thighs) plus weight |
| **🥗 Nutrition Tracking** | Set daily goals for calories, water & protein. Track intake with visual progress bars |
| **📈 Workout Charts** | Visualize workout history with line charts (sets vs reps, sets vs weight) |
| **📧 Email System** | Async email verification & password reset via Celery tasks |
| **🛡️ Rate Limiting** | API throttling — 50 req/min (anonymous), 60 req/min (authenticated) |

---

## 🛠️ Tech Stack

### Backend (`/backend`)

| Technology | Version | Purpose |
|---|---|---|
| [Python](https://python.org/) | 3.12+ | Runtime |
| [Django](https://www.djangoproject.com/) | 5.1.3 | Web framework |
| [Django REST Framework](https://www.django-rest-framework.org/) | 3.15.2 | REST API toolkit |
| [PostgreSQL](https://www.postgresql.org/) | — | Relational database |
| [SimpleJWT](https://django-rest-framework-simplejwt.readthedocs.io/) | — | JWT authentication (access: 60min, refresh: 1day) |
| [django-filter](https://django-filter.readthedocs.io/) | 24.3 | Advanced queryset filtering |
| [django-cors-headers](https://github.com/adamchainz/django-cors-headers) | 4.6.0 | Cross-origin requests |
| [django-jazzmin](https://django-jazzmin.readthedocs.io/) | 3.0.1 | Admin panel theming |
| [Pillow](https://pillow.readthedocs.io/) | 10.0.0 | Image handling |
| [Poetry](https://python-poetry.org/) | — | Dependency management |
| [pytest](https://pytest.org/) + [pytest-django](https://pytest-django.readthedocs.io/) | — | Testing & coverage |

### Mobile (`/mobile`)

| Technology | Version | Purpose |
|---|---|---|
| [React Native](https://reactnative.dev/) | 0.76.3 | Cross-platform mobile framework |
| [Expo](https://expo.dev/) | SDK 52 | Managed workflow & dev tooling |
| [Expo Router](https://docs.expo.dev/router/introduction/) | 4.x | File-based navigation |
| [NativeWind](https://www.nativewind.dev/) | 4.x | Tailwind CSS for React Native |
| [Zustand](https://zustand-demo.pmnd.rs/) | 5.x | Lightweight state management |
| [react-native-chart-kit](https://github.com/indiespirit/react-native-chart-kit) | 6.12.0 | Line charts for progress visualization |
| [react-native-element-dropdown](https://github.com/hoaphantn7604/react-native-element-dropdown) | 2.12.2 | Dropdown/select inputs |
| [React Native Reanimated](https://docs.swmansion.com/react-native-reanimated/) | 3.16.3 | Animations engine |
| TypeScript | 5.3 | Type safety |
| [pnpm](https://pnpm.io/) | — | Package manager |

---

## 📁 Project Structure

```
gymApp/
├── backend/
│   ├── gym/                          # Django project config
│   │   ├── settings.py               # Settings (DB, JWT, DRF, throttling)
│   │   ├── urls.py                   # Root URL routing (api/ prefix)
│   │   ├── .env                      # Environment variables
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── users/                        # Auth & user management app
│   │   ├── models.py                 # Custom User (extends AbstractUser)
│   │   ├── views.py                  # SignUp, SignIn, Logout, Token, Email, Password views
│   │   ├── serializers.py            # Auth serializers (signup, signin, token, password)
│   │   ├── tokens.py                 # TimestampSigner for email/password tokens
│   │   ├── tasks.py                  # Celery tasks (verification & reset emails)
│   │   ├── urls.py
│   │   └── tests/                    # Auth & token tests
│   ├── exercises/                    # Exercise tracking app
│   │   ├── models.py                 # Exercise, Template, Session, Set
│   │   ├── views.py                  # ViewSets for all 4 models
│   │   ├── serializers.py            # Model serializers
│   │   ├── filters.py               # Exercise filtering (bodypart, equipment, etc.)
│   │   ├── urls.py                   # DRF router
│   │   ├── management/commands/
│   │   │   └── seed_exercises.py     # Seeds 20 exercises + templates/sessions/sets
│   │   └── tests/                    # API, filter & model tests
│   ├── stats/                        # Body measurement tracking app
│   │   ├── models.py                 # BodyMeasurement (16 measurement fields)
│   │   ├── views.py                  # BodyMeasurementViewSet
│   │   ├── serializers.py
│   │   └── urls.py
│   ├── conftest.py                   # Pytest fixtures (api_client, authenticated_client)
│   ├── manage.py
│   ├── pyproject.toml                # Poetry dependencies
│   └── pytest.ini
│
├── mobile/
│   ├── app/                          # Expo Router (file-based routing)
│   │   ├── _layout.tsx               # Root layout (Slot + global CSS)
│   │   ├── index.tsx                 # Entry → redirects to /auth
│   │   ├── auth.tsx                  # Login / Signup screen
│   │   └── (tabs)/                   # Bottom tab navigator
│   │       ├── _layout.tsx           # Tab layout (5 tabs)
│   │       ├── index.tsx             # Exercises list
│   │       ├── two.tsx               # Body Measurements form
│   │       ├── three.tsx             # Nutrition Tracker
│   │       ├── four.tsx              # Workout Session
│   │       └── five.tsx              # Workout Charts
│   ├── @types/                       # Type declarations
│   │   └── api.d.ts                  # API type definitions
│   ├── components/                   # Reusable UI components
│   │   ├── Themed.tsx                # Theme-aware Text & View
│   │   └── ExternalLink.tsx
│   ├── constants/
│   │   └── Colors.ts                 # Light/dark theme palette
│   ├── services/
│   │   └── auth.ts                   # Auth API service (login, signup)
│   ├── utils/
│   │   └── tokenStorage.ts           # Secure token storage utility
│   ├── assets/                       # Fonts & images
│   │   └── fonts/SpaceMono-Regular.ttf
│   ├── global.css                    # Tailwind base/components/utilities
│   ├── tailwind.config.js            # NativeWind config
│   ├── metro.config.js               # Metro bundler + NativeWind
│   ├── app.json                      # Expo config (new architecture enabled)
│   ├── package.json
│   └── pnpm-lock.yaml
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- **Python** ≥ 3.12
- **Poetry** — [install guide](https://python-poetry.org/docs/#installation)
- **PostgreSQL** — running locally on port `5432`
- **Node.js** ≥ 18
- **pnpm** — [install guide](https://pnpm.io/installation)
- **Expo Go** app on your phone ([Android](https://play.google.com/store/apps/details?id=host.exp.exponent) / [iOS](https://apps.apple.com/app/expo-go/id982107779))
- *(Optional)* Redis or RabbitMQ — for Celery async tasks

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/gymApp.git
cd gymApp
```

### 2️⃣ Database Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE gym;
```

> The app connects to `localhost:5432` with user `postgres` by default. Update `gym/settings.py` if your setup differs.

### 3️⃣ Backend Setup

```bash
cd backend

# Install dependencies
poetry install

# Activate the virtual environment
poetry shell

# Run migrations
python manage.py migrate

# Seed the database with 20 sample exercises
python manage.py seed_exercises

# Create an admin user (optional)
python manage.py createsuperuser

# Start the dev server
python manage.py runserver
```

Create a `.env` file in `backend/gym/`:

```env
PASSWORD=your_postgres_password
```

The API will be running at `http://localhost:8000`. The admin panel (Jazzmin-themed) is available at `http://localhost:8000/admin/`.

### 4️⃣ Mobile Setup

```bash
cd mobile

# Install dependencies
pnpm install

# Start the Expo dev server
pnpm start
```

> **Note:** The mobile app connects to `http://10.0.2.2:8000/api` by default — this is the Android emulator's alias for `localhost`. If you're using a physical device or iOS simulator, update the API URL in the relevant screen files to your machine's local IP address.

Scan the QR code with **Expo Go** on your device, or press:
- `a` — Open on Android emulator
- `i` — Open on iOS simulator
- `w` — Open in web browser

---

## 📡 API Reference

**Base URL:** `http://localhost:8000/api/`

All endpoints are prefixed with `/api/`. Protected endpoints require the header:
```
Authorization: Bearer <access_token>
```

### Auth — `/api/`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `POST` | `/signup/` | ✗ | Register (email, name, password) → JWT tokens + user |
| `POST` | `/signin/` | ✗ | Login (email, password) → JWT tokens + user |
| `POST` | `/refresh-token/` | ✗ | Refresh access token using refresh_token |
| `POST` | `/logout/` | ✓ | Blacklist refresh token |
| `POST` | `/verify-email/` | ✗ | Verify email with token |
| `POST` | `/forgot-password/` | ✗ | Request password reset email |
| `POST` | `/reset-password/` | ✗ | Reset password with token + new_password |

### Exercises — `/api/exercises/`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/exercises/` | ✗* | List exercises (paginated, filterable, searchable) |
| `POST` | `/exercises/` | ✗* | Create a new exercise |
| `GET` | `/exercises/{id}/` | ✗* | Get exercise details |
| `PUT/PATCH` | `/exercises/{id}/` | ✗* | Update exercise |
| `DELETE` | `/exercises/{id}/` | ✗* | Delete exercise |

### Templates — `/api/templates/`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/templates/` | ✗* | List workout templates |
| `POST` | `/templates/` | ✗* | Create template (name + exercises M2M) |
| `GET/PUT/PATCH/DELETE` | `/templates/{id}/` | ✗* | Template CRUD |

### Sessions — `/api/sessions/`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/sessions/` | ✗* | List workout sessions |
| `POST` | `/sessions/` | ✗* | Create session (from template or standalone) |
| `POST` | `/sessions/{id}/complete/` | ✗* | Mark session as completed |
| `GET/PUT/PATCH/DELETE` | `/sessions/{id}/` | ✗* | Session CRUD |

### Sets — `/api/sets/`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/sets/` | ✗* | List all sets |
| `POST` | `/sets/` | ✗* | Create set (session, exercise, kg, reps) |
| `GET/PUT/PATCH/DELETE` | `/sets/{id}/` | ✗* | Set CRUD |

### Body Measurements — `/api/measurements/`

| Method | Endpoint | Auth | Description |
|--------|----------|:----:|-------------|
| `GET` | `/measurements/` | ✗* | List body measurements |
| `POST` | `/measurements/` | ✗* | Create measurement (weight + 16 body fields) |
| `GET/PUT/PATCH/DELETE` | `/measurements/{id}/` | ✗* | Measurement CRUD |

> **\*** These endpoints currently use `AllowAny` permissions during development. The global default is `IsAuthenticated`.

### Filtering & Search (Exercises)

| Parameter | Type | Example |
|-----------|------|---------|
| `search` | text | `?search=bench` (searches name + description) |
| `bodypart` | exact (case-insensitive) | `?bodypart=chest` |
| `equipment` | exact | `?equipment=barbell` |
| `difficulty` | exact | `?difficulty=intermediate` |
| `tags` | JSON contains | `?tags=compound` |

**Pagination:** 20 items per page (`?page=2`)

---



## 🧪 Testing

### Backend

Tests are configured with **pytest** + **pytest-django** + **pytest-cov**.

```bash
cd backend

# Run all tests
pytest

# Run with coverage report
pytest --cov

# Run specific test files
pytest exercises/tests/test_api.py
pytest users/tests/test_auth.py
```


---

## 🧰 Scripts Reference

### Backend

| Command | Description |
|---------|-------------|
| `poetry install` | Install Python dependencies |
| `python manage.py runserver` | Start Django dev server |
| `python manage.py migrate` | Apply database migrations |
| `python manage.py seed_exercises` | Seed DB with 20 sample exercises |
| `python manage.py createsuperuser` | Create admin user |
| `pytest` | Run test suite |
| `pytest --cov` | Run tests with coverage |

### Mobile

| Command | Description |
|---------|-------------|
| `pnpm install` | Install Node dependencies |
| `pnpm start` | Start Expo dev server |
| `pnpm android` | Launch on Android |
| `pnpm ios` | Launch on iOS |
| `pnpm web` | Launch in browser |
| `pnpm test` | Run Jest tests |

---

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** 

---

