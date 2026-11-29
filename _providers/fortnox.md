---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Fortnox Agentic Access
  operation_count: 42
  slug: fortnox-agentic-access
  summary_line: 42 operations · 21 acting
api_count: 1
apis:
- baseURL: wss://ws.fortnox.se/topics-v1
  baseurl_source: declared
  description: Duplex WebSocket stream at wss://ws.fortnox.se/topics-v1 that pushes minimal change-notification events across domains (invoices, supplier-invoices, customers, articles, orders, offers, vouchers, proj
  name: Fortnox Topics WebSocket API
  slug: fortnox-topics-websocket-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Chart of accounts.
  name: Fortnox Accounts API
  slug: fortnox-accounts-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Article (product/service) register.
  name: Fortnox Articles API
  slug: fortnox-articles-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Customer register.
  name: Fortnox Customers API
  slug: fortnox-customers-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Financial (accounting) years.
  name: Fortnox Financial Years API
  slug: fortnox-financial-years-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Accounts-receivable customer invoices.
  name: Fortnox Invoices API
  slug: fortnox-invoices-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Offers (quotations).
  name: Fortnox Offers API
  slug: fortnox-offers-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Sales orders.
  name: Fortnox Orders API
  slug: fortnox-orders-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Projects for tagging and reporting.
  name: Fortnox Projects API
  slug: fortnox-projects-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Inbound accounts-payable supplier invoices.
  name: Fortnox Supplier Invoices API
  slug: fortnox-supplier-invoices-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Supplier register.
  name: Fortnox Suppliers API
  slug: fortnox-suppliers-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Accounting vouchers (journal entries).
  name: Fortnox Vouchers API
  slug: fortnox-vouchers-api
artifact_total: 32
asyncapis:
- description: AsyncAPI 2.6 description of Fortnox's **real duplex WebSocket API** at `wss://ws.fortnox.se/topics-v1` (the "Topics" service). Unlike the REST API at https://api.fortnox.se/3/, this is a genuine WebSo
  name: Fortnox Topics WebSocket API
  slug: fortnox-asyncapi
collections:
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts API
  slug: open-fortnox-accounts-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Articles API
  slug: open-fortnox-articles-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Customers API
  slug: open-fortnox-customers-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Financial Years API
  slug: open-fortnox-financial-years-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Invoices API
  slug: open-fortnox-invoices-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Offers API
  slug: open-fortnox-offers-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Orders API
  slug: open-fortnox-orders-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Projects API
  slug: open-fortnox-projects-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Supplier Invoices API
  slug: open-fortnox-supplier-invoices-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Suppliers API
  slug: open-fortnox-suppliers-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Vouchers API
  slug: open-fortnox-vouchers-api
- collection_type: open
  name: Fortnox REST API
  slug: open-fortnox
common:
- group: other
  href: https://artifacts.apis.io/fortnox/capabilities/fortnox-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fortnox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fortnox/agentic-access/fortnox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fortnox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fortnox/security/fortnox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortnox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fortnox/authentication/fortnox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortnox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fortnox-ab
- group: company
  title: ''
  type: Website
  url: https://www.fortnox.se
- group: docs
  title: ''
  type: Documentation
  url: https://www.fortnox.se/developer
- group: commercial
  href: https://artifacts.apis.io/fortnox/plans/fortnox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortnox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fortnox/rate-limits/fortnox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fortnox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fortnox/finops/fortnox-finops.yml
  title: ''
  type: FinOps
  url: finops/fortnox-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fortnox.se/developer/blog
created: '2026-07-12'
description: Fortnox is a Swedish cloud accounting, ERP, and business-administration platform for small and medium-sized businesses and accounting bureaus. Its REST API at https://api.fortnox.se/3/ programmatically manages accounting and financial data - invoices, customers, articles, orders, offers, vouchers, accounts, suppliers, supplier invoices, projects, and financial years - authenticated with OAuth2 Authorization Code Flow. Fortnox also publishes a duplex WebSocket event stream at wss://ws.fortnox.se/topics-v1 that pushes minimal change notifications across domains so integrations can react to changes instead of polling.
finops:
- has_sources: true
  method: generated
  name: Fortnox Finops
  primary_unit: ''
  service_category: Business Applications
  slug: fortnox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fortnox.png
layout: provider
modified: '2026-07-12'
name: Fortnox
nav: Providers
network: true
overview: 'Fortnox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Topics WebSocket API, Accounts API, Articles API, and 9 more. Tagged areas include Accounting, ERP, Invoicing, Bookkeeping, and Sweden.


  The Fortnox catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fortnox''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Fortnox Plans Pricing
  plan_count: 6
  slug: fortnox-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Fortnox Rate Limits
  slug: fortnox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Fortnox — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: fortnox-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fortnox/fortnox-2026-07-25T215012.png
security:
- kind: authentication
  name: Fortnox Authentication
  slug: fortnox-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Fortnox Domain Security
  slug: fortnox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fortnox
tags:
- Accounting
- ERP
- Invoicing
- Bookkeeping
- Sweden
- Nordic
- Finance
- Vouchers
- Customers
- Software-as-a-Service
- Real-Time
website: https://www.fortnox.se
---
