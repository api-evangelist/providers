---
access_model:
  confidence: low
  label: Paid (free trial) · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: GraphQL surface for quotes - the pre-invoice document in Printavo. Query a single quote or a paginated quotes connection, and create, update, delete, or duplicate quotes via the quoteCreate, quoteUpda
  name: Printavo Quotes API
  slug: printavo-quotes-api
- description: GraphQL surface for invoices - a quote that has been converted into a billable order. Query a single invoice or an invoices connection, and update, delete, or duplicate invoices via the invoiceUpdate,
  name: Printavo Invoices API
  slug: printavo-invoices-api
- description: GraphQL surface for orders, where an order is the union of quotes and invoices. Query a single order or a paginated orders connection with filtering by production dates and statuses and sorting option
  name: Printavo Orders API
  slug: printavo-orders-api
- description: 'GraphQL surface for customers (companies) and their contacts. Query single or plural customers and contacts, and create, update, or delete them via the customerCreate, customerUpdate, customerDelete, '
  name: Printavo Customers and Contacts API
  slug: printavo-customers-api
- description: 'GraphQL surface for the products, garments, and decoration that make up an order. Query line items and line item groups, and create, update, or delete line items, line item groups, imprints, and fees '
  name: Printavo Line Items API
  slug: printavo-line-items-api
- description: 'GraphQL surface for the production statuses that track an order through the shop. Query a single status or a statuses connection, and move an order between stages with the statusUpdate mutation. Each '
  name: Printavo Statuses API
  slug: printavo-statuses-api
- description: GraphQL surface for tasks and approval requests attached to quotes, invoices, and orders. Query single or plural tasks with sorting, and create, update, or delete tasks via taskCreate, taskUpdate, and
  name: Printavo Tasks API
  slug: printavo-tasks-api
- description: GraphQL surface for payments and money movement. Query transactions, transaction details, and payment requests, and record, update, or delete payments via transactionPaymentCreate, transactionPaymentU
  name: Printavo Payments API
  slug: printavo-payments-api
- description: 'GraphQL surface for Printavo Merch online stores. Query merch orders and merch stores (a separately priced add-on) to pull group-store sales into the same order and production workflow as the rest of '
  name: Printavo Merch API
  slug: printavo-merch-api
artifact_total: 14
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.printavo.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/printavo/security/printavo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printavo-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printavo
- group: company
  title: ''
  type: Website
  url: https://www.printavo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.printavo.com/docs/api/v2
- group: commercial
  href: https://artifacts.apis.io/printavo/plans/printavo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printavo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/printavo/rate-limits/printavo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/printavo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/printavo/finops/printavo-finops.yml
  title: ''
  type: FinOps
  url: finops/printavo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.printavo.com/blog/
created: '2026-07-11'
description: Printavo is print shop management software for screen printers, embroiderers, and other decorated-apparel businesses, covering quotes, invoices, orders, customers, line items, production statuses, tasks, payments, and merch stores. Printavo exposes a public GraphQL API (API v2) at www.printavo.com/api/v2 that supersedes its legacy REST API. The GraphQL API is authenticated with an account email plus an API token and is gated to Printavo's Premium subscription tier; the API reference and GraphQL schema are publicly documented at www.printavo.com/docs/api/v2.
finops:
- has_sources: true
  method: generated
  name: Printavo Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: printavo-finops
  template: false
graphqls:
- description: Printavo API v2 is a **native GraphQL API** for print shop management - quotes,
  name: Printavo API v2 (GraphQL)
  slug: printavo-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printavo.png
layout: provider
modified: '2026-10-06'
name: Printavo
nav: Providers
network: true
overview: 'Printavo is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Print Shop Management, Screen Printing, Embroidery, Quotes, and Invoices.


  Printavo''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Printavo Plans Pricing
  plan_count: 5
  slug: printavo-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Printavo Rate Limits
  slug: printavo-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/printavo/printavo-2026-09-02T152036.png
security:
- kind: domain-security
  name: Printavo Domain Security
  slug: printavo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: printavo
tags:
- Print Shop Management
- Screen Printing
- Embroidery
- Quotes
- Invoices
- Order
- GraphQL
- Decorated Apparel
website: https://www.printavo.com/
---
