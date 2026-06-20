# Roofing Estimator - Project Brief

## Vision
A web dashboard where roofing contractors can quickly build professional quotes, generate branded PDF estimates, and track quote status through the sales pipeline.

## Target Market
Small to medium roofing contractors who currently struggle with creating professional quotes and tracking their sales pipeline. Willing to pay $100+/month for time savings and professional appearance.

## MVP Scope

### Core Features
1. **Quote Builder** - Template-based quote creation with materials, labor, timeline, and terms
2. **PDF Generation** - Professional, branded quote documents ready to send
3. **Quote Status Tracking** - Dashboard showing pending, sent, accepted, rejected quotes with follow-up reminders

### Out of Scope (v2+)
- Lead capture from multiple sources
- Site assessment scheduling  
- Customer communication tools
- Material cost database integration
- Project management after quote acceptance

### Key User Flows
1. **Create Quote:** Contractor logs in → uses template → fills materials/labor/timeline → generates PDF
2. **Track Pipeline:** Contractor views dashboard → sees all quotes by status → follows up on pending quotes

## Tech Stack

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Frontend | Next.js (React) | Perfect for business dashboards, built-in API routes |
| Backend | Next.js API Routes | Keep everything in one codebase, simpler deployment |
| Database | PostgreSQL | Rock-solid for business data, great for quotes/customers |
| ORM | Prisma | Excellent with Next.js, type-safe database queries |
| Auth | NextAuth.js | Secure contractor login, simplified config |
| Styling | Tailwind CSS + shadcn/ui | Professional components, fast development |
| PDF Generation | React-PDF + Puppeteer fallback | Generate quotes as PDFs from React components |
| File Storage | Vercel Blob | For contractor logos, quote attachments, generated PDFs |
| Deployment | Vercel | Zero-config deployment, scales automatically |

## Database Schema (Preliminary)

```sql
-- Contractors (users)
contractors {
  id: uuid
  email: string
  password_hash: string
  company_name: string
  phone: string
  logo_url?: string
  created_at: timestamp
}

-- Customers
customers {
  id: uuid
  contractor_id: uuid (fk)
  name: string
  email: string
  phone: string
  address: text
  created_at: timestamp
}

-- Quotes
quotes {
  id: uuid
  contractor_id: uuid (fk)
  customer_id: uuid (fk)
  quote_number: string
  status: enum (draft, sent, viewed, accepted, rejected)
  materials_cost: decimal
  labor_cost: decimal
  total_cost: decimal
  timeline_weeks: integer
  notes: text
  created_at: timestamp
  sent_at?: timestamp
  expires_at?: timestamp
}

-- Quote Line Items
quote_items {
  id: uuid
  quote_id: uuid (fk)
  description: string
  quantity: decimal
  unit_price: decimal
  total: decimal
}
```

## Timeline
**Target: 4-6 weeks MVP**

- Week 1: Project setup, auth, basic dashboard
- Week 2: Quote builder functionality
- Week 3: PDF generation, file storage
- Week 4: Status tracking, pipeline dashboard
- Week 5-6: Polish, testing, deployment

## Success Metrics
- 5+ contractors actively creating quotes
- Average 3+ quotes per contractor per week
- 80%+ quote-to-PDF conversion rate
- Positive feedback on professional appearance

## Repository
- **Name:** `roofing-estimator`
- **Description:** Professional quote management dashboard for roofing contractors
- **Visibility:** Private (for now)