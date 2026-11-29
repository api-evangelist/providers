---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 9
apis:
- description: 'Programmatically create, list, retrieve, and update bills and vendor invoices flowing through Airbase''s AP automation - including bill line items, approval state, payment status, and payment method - '
  name: Airbase Bills & AP Automation API
  slug: airbase-bills-ap-api
- description: Create and track guided purchase requests and purchase orders, including intake details, line items, vendor and GL coding, budget checks, and the approval milestones a request transitions through. Air
  name: Airbase Purchase Requests & Orders API
  slug: airbase-purchase-orders-api
- description: Manage the vendor/supplier master record - create, list, retrieve, and update vendors, their payment details, tax and onboarding information, and the relationships that bills, purchase orders, and pay
  name: Airbase Vendors API
  slug: airbase-vendors-api
- description: Access Airbase corporate and virtual card programs - list cards, card holders, spend limits and controls, and their associated policies - to reconcile card spend against budgets and the general ledger
  name: Airbase Corporate Cards API
  slug: airbase-cards-api
- description: Pull unified transaction and spend data across cards, bills, and reimbursements - amounts, merchants, dates, GL coding, and reconciliation status - for reporting, analytics, and closing the books. End
  name: Airbase Transactions API
  slug: airbase-transactions-api
- description: Create and track employee expense reimbursements and out-of-pocket claims - receipts, line items, approval state, and payout status - as part of Airbase's expense management workflows. Endpoints model
  name: Airbase Expense Reimbursements API
  slug: airbase-reimbursements-api
- description: Inspect and act on the multi-step approval workflows that gate purchase requests, bills, cards, and reimbursements - approvers, policy rules, current state, and milestone transitions. Approval milesto
  name: Airbase Approvals API
  slug: airbase-approvals-api
- description: Read and push general-ledger coding and accounting records so spend stays in sync with the ERP/GL. Airbase promotes a REST API specifically for building custom ERP/GL connections for systems not on it
  name: Airbase GL & Accounting Sync API
  slug: airbase-gl-accounting-sync-api
- description: 'Register and manage webhook subscriptions so external systems receive Airbase events - for example a purchase request being approved or a workflow transitioning through a milestone - as JSON payloads '
  name: Airbase Webhooks Management API
  slug: airbase-webhooks-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/airbase/security/airbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airbase-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airbase
- group: company
  title: ''
  type: Website
  url: https://www.airbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.airbase.io/
- group: commercial
  href: https://artifacts.apis.io/airbase/plans/airbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airbase/rate-limits/airbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airbase/finops/airbase-finops.yml
  title: ''
  type: FinOps
  url: finops/airbase-finops.yml
created: '2026-07-03'
description: Airbase is a modern spend management platform for finance teams that combines accounts-payable (AP) automation and bill pay, guided procurement and purchase orders, corporate cards, and expense reimbursements on a single system with real-time general-ledger sync. Airbase Inc. was acquired by Paylocity in a ~$325M deal announced September 4, 2024 and completed October 1, 2024, and now operates as "Airbase by Paylocity," extending Paylocity's HCM suite into the office of the CFO. Airbase exposes a developer platform at developer.airbase.io (REST API reference, OpenAPI/Swagger, Postman and Insomnia collections, a webhooks management API, an OAuth playground, and a sandbox) used to build custom connections for systems not covered by the pre-built integrations. API access is account-gated - credentials are generated inside the customer's Airbase/Paylocity tenant rather than through open self-serve signup - so the logical APIs below are honestly modeled from the documented product
  surface and developer portal, and the exact endpoint paths and base URL are not publicly reproduced here (endpointsModeled).
finops:
- has_sources: true
  method: generated
  name: Airbase Finops
  primary_unit: ''
  service_category: Financial Management and Spend Management
  slug: airbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airbase.png
layout: provider
modified: '2026-07-03'
name: Airbase
nav: Providers
network: true
overview: 'Airbase is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Spend Management, Accounts Payable, Bill Pay, Procurement, and Corporate Cards.


  Airbase''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Airbase Plans Pricing
  plan_count: 2
  slug: airbase-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Airbase Rate Limits
  slug: airbase-rate-limits
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airbase/airbase-2026-07-25T195412.png
security:
- kind: domain-security
  name: Airbase Domain Security
  slug: airbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airbase
tags:
- Spend Management
- Accounts Payable
- Bill Pay
- Procurement
- Corporate Cards
- Expense Management
- Fintech
- Paylocity
- Gated API
website: https://www.airbase.com/
---
