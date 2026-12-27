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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing programmatic access to Wave accounting features including businesses, customers, invoices, products, accounts, transactions, vendors, taxes, and webhooks.
  name: Wave Financial GraphQL API
  slug: wave-financial-graphql-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/wave-financial/security/wave-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wave-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.waveapps.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.waveapps.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/waveapps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waveapps
- group: company
  title: ''
  type: Blog
  url: https://www.waveapps.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.waveapps.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.waveapps.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/wave_financial
- group: commercial
  href: https://artifacts.apis.io/wave-financial/plans/wave-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wave-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wave-financial/rate-limits/wave-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wave-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wave-financial/finops/wave-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/wave-financial-finops.yml
created: 2026-06-13
description: Free accounting software for small businesses with a GraphQL API for managing invoices, estimates, customers, products, accounts, and financial reporting. The API uses OAuth 2.0 for authentication and supports operations for businesses, customers, invoices, transactions, vendors, taxes, and webhooks.
finops:
- has_sources: false
  method: generated
  name: Wave Financial Finops
  primary_unit: ''
  service_category: ''
  slug: wave-financial-finops
  template: true
graphqls:
- description: Wave Financial provides a public GraphQL API for programmatic access to its small-business accounting and invoicing platform. The API covers core business data including businesses, customers, invoice
  name: Wave Financial GraphQL API
  slug: wave-financial-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wave-financial.png
layout: provider
modified: '2026-06-13'
name: Wave Financial
nav: Providers
network: true
overview: 'Wave Financial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Invoicing, Finance, Small Business, and Bookkeeping.


  Wave Financial''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Wave Financial Plans Pricing
  plan_count: 3
  slug: wave-financial-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Wave Financial Rate Limits
  slug: wave-financial-rate-limits
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 30.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 28.6
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wave-financial/wave-financial-2026-06-20T201254.png
security:
- kind: domain-security
  name: Wave Financial Domain Security
  slug: wave-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wave-financial
tags:
- Accounting
- Invoicing
- Finance
- Small Business
- Bookkeeping
- Payments
website: https://www.waveapps.com
---
