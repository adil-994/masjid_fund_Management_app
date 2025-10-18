# Fund Management System - Architecture Diagram

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT BROWSER                           │
│                    (Desktop/Mobile/Tablet)                       │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP/HTTPS
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                       FLASK APPLICATION                          │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                    APPLICATION FACTORY                     │  │
│  │                      (app/__init__.py)                     │  │
│  └────────────┬──────────────────────────┬────────────────────┘  │
│               │                          │                        │
│  ┌────────────▼────────────┐  ┌─────────▼──────────┐            │
│  │   AUTH BLUEPRINT        │  │   MAIN BLUEPRINT   │            │
│  │   (app/auth/)           │  │   (app/main/)      │            │
│  │  • Login                │  │  • Dashboard       │            │
│  │  • Logout               │  │  • Donors          │            │
│  │  • Register             │  │  • Donations       │            │
│  └────────────┬────────────┘  │  • Expenses        │            │
│               │               │  • Reports         │            │
│               │               └─────────┬──────────┘            │
│               │                         │                        │
│  ┌────────────▼─────────────────────────▼────────────┐          │
│  │              FORMS (Flask-WTF)                     │          │
│  │  • LoginForm                                       │          │
│  │  • RegistrationForm                                │          │
│  │  • DonorForm                                       │          │
│  │  • DonationForm                                    │          │
│  │  • ExpenseForm                                     │          │
│  └────────────┬───────────────────────────────────────┘          │
│               │                                                  │
│  ┌────────────▼───────────────────────────────────────┐          │
│  │           ORM LAYER (SQLAlchemy)                   │          │
│  │  • User Model                                      │          │
│  │  • Role Model                                      │          │
│  │  • Donor Model                                     │          │
│  │  • Donation Model                                  │          │
│  │  • Expense Model                                   │          │
│  │  • AuditLog Model                                  │          │
│  │  • Message Model                                   │          │
│  └────────────┬───────────────────────────────────────┘          │
└───────────────┼──────────────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────────────┐
│                         DATABASE                                 │
│                   (SQLite / PostgreSQL)                          │
│  ┌────────┐  ┌────────┐  ┌─────────┐  ┌──────────┐             │
│  │ users  │  │ roles  │  │ donors  │  │donations │             │
│  └────────┘  └────────┘  └─────────┘  └──────────┘             │
│  ┌────────┐  ┌──────────┐  ┌──────────┐                        │
│  │expenses│  │audit_logs│  │ messages │                        │
│  └────────┘  └──────────┘  └──────────┘                        │
└─────────────────────────────────────────────────────────────────┘
```

## Request Flow

```
1. User Request
   ↓
2. Flask Route Handler
   ↓
3. Form Validation (if POST)
   ↓
4. Business Logic
   ↓
5. Database Query/Update
   ↓
6. Template Rendering
   ↓
7. HTML Response
   ↓
8. Browser Display
```

## Authentication Flow

```
┌────────┐                                    ┌──────────┐
│ User   │                                    │ Database │
└───┬────┘                                    └────┬─────┘
    │                                              │
    │ 1. Enter email & password                   │
    ├────────────────────────────►                │
    │                                              │
    │ 2. Submit login form                        │
    ├────────────────────────────►                │
    │                                              │
    │                         3. Query user by email
    │                              ├──────────────►│
    │                              │               │
    │                         4. Return user data  │
    │                              │◄──────────────┤
    │                                              │
    │ 5. Verify password hash                     │
    │                                              │
    │ 6. Create session (if valid)                │
    │◄────────────────────────────┤               │
    │                                              │
    │ 7. Redirect to dashboard                    │
    │◄────────────────────────────┤               │
    │                                              │
```

## Data Model Relationships

```
┌─────────┐
│  Role   │
└────┬────┘
     │ 1:N
     │
┌────▼────┐         ┌──────────┐
│  User   │────────►│ AuditLog │
└────┬────┘  1:N    └──────────┘
     │
     │ records
     │
     ├──────────┬──────────┐
     │ 1:N      │ 1:N      │
     ▼          ▼          │
┌─────────┐ ┌─────────┐   │
│Donation │ │ Expense │   │
└─────────┘ └─────────┘   │
     ▲                     │
     │ N:1                 │
     │                     │
┌────┴────┐                │
│  Donor  │◄───────────────┘
└────┬────┘     1:N
     │
     │ 1:N
     ▼
┌─────────┐
│ Message │
└─────────┘
```

## Component Interaction

```
┌──────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐               │
│  │Templates │  │   CSS    │  │JavaScript│               │
│  │ (Jinja2) │  │(Bootstrap│  │ (Vanilla)│               │
│  └──────────┘  └──────────┘  └──────────┘               │
└─────────────────────────┬────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────┐
│                    APPLICATION LAYER                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐               │
│  │ Routes   │  │  Forms   │  │Extensions│               │
│  │(Blueprnt)│  │ (WTForms)│  │(Flask-*) │               │
│  └──────────┘  └──────────┘  └──────────┘               │
└─────────────────────────┬────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐               │
│  │ Models   │  │Validators│  │  Utils   │               │
│  │(Classes) │  │          │  │          │               │
│  └──────────┘  └──────────┘  └──────────┘               │
└─────────────────────────┬────────────────────────────────┘
                          │
┌─────────────────────────▼────────────────────────────────┐
│                      DATA LAYER                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐               │
│  │SQLAlchemy│  │Migrations│  │ Database │               │
│  │   ORM    │  │ (Alembic)│  │ (SQLite) │               │
│  └──────────┘  └──────────┘  └──────────┘               │
└──────────────────────────────────────────────────────────┘
```

## File Organization Pattern

```
app/
├── __init__.py          ← App factory, blueprint registration
├── extensions.py        ← Extension objects (db, migrate, login_manager)
│
├── blueprints/
│   ├── auth/           ← Authentication domain
│   │   ├── __init__.py ← Blueprint definition
│   │   ├── routes.py   ← Route handlers
│   │   └── forms.py    ← Form definitions
│   │
│   └── main/           ← Main application domain
│       ├── __init__.py ← Blueprint definition
│       ├── routes.py   ← Route handlers
│       └── forms.py    ← Form definitions
│
├── models/             ← Data models (domain entities)
│   ├── __init__.py
│   ├── user.py        ← User & Role
│   ├── donor.py       ← Donor
│   ├── funds.py       ← Donation & Expense
│   └── logs.py        ← AuditLog & Message
│
├── templates/          ← View layer
│   ├── base.html      ← Base template
│   ├── auth/          ← Auth templates
│   └── main/          ← Main templates
│
└── static/            ← Static assets
    ├── css/           ← Stylesheets
    └── js/            ← JavaScript
```

## Security Architecture

```
┌─────────────────────────────────────────────────────┐
│              SECURITY LAYERS                        │
│                                                     │
│  Layer 1: HTTPS/SSL (Transport Security)           │
│          └─► Encrypted communication                │
│                                                     │
│  Layer 2: CSRF Protection (Flask-WTF)              │
│          └─► Token-based form protection           │
│                                                     │
│  Layer 3: Session Management (Flask-Login)         │
│          └─► Secure session handling               │
│                                                     │
│  Layer 4: Password Hashing (Werkzeug)              │
│          └─► Bcrypt-style hashing                  │
│                                                     │
│  Layer 5: Input Validation (WTForms)               │
│          └─► Server-side validation                │
│                                                     │
│  Layer 6: SQL Injection Protection (SQLAlchemy)    │
│          └─► Parameterized queries                 │
│                                                     │
│  Layer 7: XSS Protection (Jinja2)                  │
│          └─► Auto-escaping templates               │
│                                                     │
└─────────────────────────────────────────────────────┘
```

## Deployment Architecture (Production)

```
                    ┌──────────┐
                    │  Users   │
                    └─────┬────┘
                          │
                    HTTPS │
                          ▼
                 ┌────────────────┐
                 │  Load Balancer │
                 │   (Optional)   │
                 └────────┬───────┘
                          │
                ┌─────────┴─────────┐
                │                   │
          ┌─────▼─────┐       ┌────▼──────┐
          │   Nginx   │       │   Nginx   │
          │ (Reverse  │       │ (Reverse  │
          │  Proxy)   │       │  Proxy)   │
          └─────┬─────┘       └────┬──────┘
                │                   │
          ┌─────▼─────┐       ┌────▼──────┐
          │ Gunicorn  │       │ Gunicorn  │
          │  Workers  │       │  Workers  │
          └─────┬─────┘       └────┬──────┘
                │                   │
                └─────────┬─────────┘
                          │
                    ┌─────▼─────┐
                    │   Flask   │
                    │    App    │
                    └─────┬─────┘
                          │
                    ┌─────▼─────┐
                    │PostgreSQL │
                    │ Database  │
                    └───────────┘
```

## Future Extensions

```
Current System
     │
     ├─► SMS/WhatsApp Service
     │   └─► Twilio Integration
     │
     ├─► Email Service
     │   └─► SendGrid/SMTP
     │
     ├─► PDF Generation
     │   └─► ReportLab/WeasyPrint
     │
     ├─► Excel Export
     │   └─► openpyxl/xlsxwriter
     │
     ├─► REST API
     │   └─► Flask-RESTful
     │
     └─► Analytics Dashboard
         └─► Chart.js/Plotly
```

---

This architecture provides:

- ✅ Scalability
- ✅ Maintainability
- ✅ Security
- ✅ Testability
- ✅ Extensibility
