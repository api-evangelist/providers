---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Notch Agentic Access
  operation_count: 15
  slug: notch-financial-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.notch.financial
  baseurl_source: spec
  description: The Bank Accounts API from Notch — 1 operation(s) for bank accounts.
  name: Notch Bank Accounts API
  slug: notch-financial-bank-accounts-api
- baseURL: https://api.notch.financial
  baseurl_source: spec
  description: The Customers API from Notch — 2 operation(s) for customers.
  name: Notch Customers API
  slug: notch-financial-customers-api
- baseURL: https://api.notch.financial
  baseurl_source: spec
  description: The Invoices API from Notch — 2 operation(s) for invoices.
  name: Notch Invoices API
  slug: notch-financial-invoices-api
- baseURL: https://api.notch.financial
  baseurl_source: spec
  description: The Payment Methods API from Notch — 1 operation(s) for payment methods.
  name: Notch Payment Methods API
  slug: notch-financial-payment-methods-api
- baseURL: https://api.notch.financial
  baseurl_source: spec
  description: The Payments API from Notch — 2 operation(s) for payments.
  name: Notch Payments API
  slug: notch-financial-payments-api
- baseURL: https://api.notch.financial
  baseurl_source: spec
  description: The Webhooks API from Notch — 1 operation(s) for webhooks.
  name: Notch Webhooks API
  slug: notch-financial-webhooks-api
artifact_total: 20
collections:
- collection_type: open
  name: Notch API (unreconciled capability model) Bank Accounts API
  slug: open-notch-financial-bank-accounts-api
- collection_type: open
  name: Notch API (unreconciled capability model) Bank Accounts Customers API
  slug: open-notch-financial-customers-api
- collection_type: open
  name: Notch API (unreconciled capability model) Bank Accounts Invoices API
  slug: open-notch-financial-invoices-api
- collection_type: open
  name: Notch API (unreconciled capability model) Bank Accounts Payment Methods API
  slug: open-notch-financial-payment-methods-api
- collection_type: open
  name: Notch API (unreconciled capability model) Bank Accounts Payments API
  slug: open-notch-financial-payments-api
- collection_type: open
  name: Notch API (unreconciled capability model) Bank Accounts Webhooks API
  slug: open-notch-financial-webhooks-api
- collection_type: open
  name: Notch API (unreconciled capability model)
  slug: open-notch-financial
common:
- group: other
  href: https://artifacts.apis.io/notch-financial/capabilities/notch-financial-capability-edges.yml
  title: Notch Business Capability Map
  type: CapabilityMap
  url: capabilities/notch-financial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/notch-financial/agentic-access/notch-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notch-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/notch-financial/security/notch-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notch-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/notch-financial/authentication/notch-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notch-financial-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.notch.financial/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/notchfinancial
- group: company
  title: ''
  type: Website
  url: https://www.notch.financial
- group: docs
  title: ''
  type: Documentation
  url: https://www.notch.financial/integrations
- group: commercial
  href: https://artifacts.apis.io/notch-financial/plans/notch-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notch-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/notch-financial/rate-limits/notch-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notch-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/notch-financial/finops/notch-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/notch-financial-finops.yml
created: '2026-06-21'
description: Notch is an accounts-receivable and accounts-payable automation platform purpose-built for the food and beverage and wholesale distribution industry. It automates invoicing, payment collection, payment processing, and reconciliation, with branded customer payment portals, autopay, and dual-sync accounting / ERP integrations (QuickBooks, NetSuite, Xero, Microsoft Dynamics 365). Notch describes having an API available for integration, but does not publish a public developer reference; the API surfaces modeled here are derived from documented product capabilities and are not reconciled against an official specification.
finops:
- has_sources: true
  method: generated
  name: Notch Finops
  primary_unit: ''
  service_category: Financial Operations and Payments
  slug: notch-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/notch-financial.png
layout: provider
modified: '2026-06-21'
name: Notch
nav: Providers
network: true
overview: 'Notch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bank Accounts API, Customers API, Invoices API, and 3 more. Tagged areas include Accounts Receivable, Accounts Payable, B2B Payments, Invoicing, and Fintech.


  The Notch catalog on APIs.io includes 1 Spectral governance ruleset.


  Notch''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Notch Plans Pricing
  plan_count: 1
  slug: notch-financial-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Notch Rate Limits
  slug: notch-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Notch API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: notch-financial-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/notch-financial/notch-financial-2026-08-07T185542.png
security:
- kind: authentication
  name: Notch Authentication
  slug: notch-financial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Notch Domain Security
  slug: notch-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: notch-financial
tags:
- Accounts Receivable
- Accounts Payable
- B2B Payments
- Invoicing
- Fintech
website: https://www.notch.financial
---
