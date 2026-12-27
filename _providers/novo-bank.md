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
  band: agent-aware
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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.novo.co
  baseurl_source: spec
  description: Novo business checking account data - account identity, balances, and auth. Novo does not expose a public first-party Accounts API; account connectivity is provided through the Plaid aggregator (Asset
  name: Novo Accounts
  slug: novo-accounts
- baseURL: https://www.novo.co
  baseurl_source: spec
  description: Novo transaction history and categorization used for bookkeeping and reconciliation. There is no documented public Novo Transactions API; transaction data is accessed via aggregators such as Plaid, or
  name: Novo Transactions
  slug: novo-transactions
- baseURL: https://www.novo.co
  baseurl_source: spec
  description: Novo money movement - invoicing, ACH transfers, and faster payouts (Express ACH). These capabilities are delivered through the Novo app and partner rails; no public payments API is documented for thir
  name: Novo Payments
  slug: novo-payments
artifact_total: 9
collections:
- collection_type: open
  name: Novo API
  slug: open-novo-bank
common:
- group: auth
  href: https://artifacts.apis.io/novo-bank/security/novo-bank-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/novo-bank-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/novo-bank/security/novo-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novo-bank-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/banknovo
- group: company
  title: ''
  type: Website
  url: https://www.novo.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.novo.co/integrations
- group: commercial
  href: https://artifacts.apis.io/novo-bank/plans/novo-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novo-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novo-bank/rate-limits/novo-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novo-bank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novo-bank/finops/novo-bank-finops.yml
  title: ''
  type: FinOps
  url: finops/novo-bank-finops.yml
- group: company
  title: ''
  type: Website
  url: https://novo.co
- group: company
  title: ''
  type: Blog
  url: https://novo.co/learn
- group: docs
  title: ''
  type: Documentation
  url: https://plaid.com/institutions/novo/
- group: other
  href: https://artifacts.apis.io/novo-bank/compliance/novo-bank-compliance.yml
  title: ''
  type: Attestations
  url: compliance/novo-bank-compliance.yml
created: '2026-06-20'
description: Novo is a U.S. business banking platform built for small businesses, freelancers, and self-employed professionals, offering a free business checking account, invoicing, reserves, AI-assisted bookkeeping, a business credit card, and funding. Banking services are provided by Middlesex Federal Savings, F.A. Novo does not publish a public self-service developer API; programmatic access to Novo account data is currently delivered through third-party aggregators (Plaid), and product integrations connect Novo accounts to tools like Stripe, Shopify, QuickBooks, Xero, Wise, and Square.
finops:
- has_sources: true
  method: generated
  name: Novo Finops
  primary_unit: ''
  service_category: Financial Services
  slug: novo-bank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novo-bank.png
layout: provider
modified: '2026-07-25'
name: Novo
nav: Providers
network: true
overview: 'Novo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Accounts, Transactions, and Payments. Tagged areas include Banking, Business Banking, Fintech, Small Business, and Freelancers.


  Novo''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Novo Plans Pricing
  plan_count: 4
  slug: novo-bank-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Novo Rate Limits
  slug: novo-bank-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.08
      facet: regulatory
      mean: 20.4
      score: 6.5
      weight: 0.15
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/novo-bank/novo-bank-2026-06-20T190435.png
security:
- kind: domain-security
  name: Novo Domain Security
  slug: novo-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Novo Trust Center
  slug: novo-bank-trust-center
  summary_line: SOC 2
slug: novo-bank
tags:
- Banking
- Business Banking
- Fintech
- Small Business
- Freelancers
- Payments
website: https://www.novo.co/
---
