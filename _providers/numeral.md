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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Numeral Agentic Access
  operation_count: 16
  slug: numeral-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- description: 'Sales-tax return filing and remittance (Autofile) across all US states, driven by recorded transactions. Filing and remittance are delivered as managed platform services rather than self-serve public '
  name: Numeral Filings API
  slug: filings
- description: State sales-tax registration (Autoregister) and physical/economic nexus monitoring with state-crossing alerts. Provided as managed platform services on top of API-captured transaction data rather than
  name: Numeral Registrations & Nexus API
  slug: registrations-nexus
- description: Event notifications for compliance and transaction lifecycle changes (e.g., filing, registration, and nexus events). Webhook delivery is offered through the Numeral platform; no public webhook subscri
  name: Numeral Webhooks
  slug: webhooks
- baseURL: https://api.numeralhq.com
  baseurl_source: declared
  description: The Customers API from Numeral — 2 operation(s) for customers.
  name: Numeral Customers API
  slug: numeral-customers-api
- baseURL: https://api.numeralhq.com
  baseurl_source: declared
  description: The Health API from Numeral — 1 operation(s) for health.
  name: Numeral Health API
  slug: numeral-health-api
- baseURL: https://api.numeralhq.com
  baseurl_source: declared
  description: The Products API from Numeral — 2 operation(s) for products.
  name: Numeral Products API
  slug: numeral-products-api
- baseURL: https://api.numeralhq.com
  baseurl_source: declared
  description: The Refunds API from Numeral — 3 operation(s) for refunds.
  name: Numeral Refunds API
  slug: numeral-refunds-api
- baseURL: https://api.numeralhq.com
  baseurl_source: declared
  description: The Tax Calculations API from Numeral — 2 operation(s) for tax calculations.
  name: Numeral Tax Calculations API
  slug: numeral-tax-calculations-api
- baseURL: https://api.numeralhq.com
  baseurl_source: declared
  description: The Transactions API from Numeral — 2 operation(s) for transactions.
  name: Numeral Transactions API
  slug: numeral-transactions-api
artifact_total: 23
collections:
- collection_type: open
  name: Numeral Customers API
  slug: open-numeral-customers-api
- collection_type: open
  name: Numeral Customers Health API
  slug: open-numeral-health-api
- collection_type: open
  name: Numeral Customers Products API
  slug: open-numeral-products-api
- collection_type: open
  name: Numeral Customers Refunds API
  slug: open-numeral-refunds-api
- collection_type: open
  name: Numeral Customers Tax Calculations API
  slug: open-numeral-tax-calculations-api
- collection_type: open
  name: Numeral Customers Transactions API
  slug: open-numeral-transactions-api
- collection_type: open
  name: Numeral API
  slug: open-numeral
common:
- group: company
  title: ''
  type: Blog
  url: https://www.numeral.com/blog
- group: other
  href: https://artifacts.apis.io/numeral/capabilities/numeral-capability-edges.yml
  title: Numeral Business Capability Map
  type: CapabilityMap
  url: capabilities/numeral-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/numeral/agentic-access/numeral-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/numeral-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/numeral/security/numeral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numeral-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/numeral/authentication/numeral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numeral-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/numeralhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/numeralhq
- group: company
  title: ''
  type: Website
  url: https://www.numeral.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.numeral.com/api-reference/introduction
- group: commercial
  href: https://artifacts.apis.io/numeral/plans/numeral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numeral-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/numeral/rate-limits/numeral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/numeral-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/numeral/finops/numeral-finops.yml
  title: ''
  type: FinOps
  url: finops/numeral-finops.yml
created: '2026-06-21'
description: Numeral (Numeral HQ) is a sales-tax compliance and automation platform for ecommerce and SaaS companies. Its REST API calculates real-time sales tax by customer location at state, county, city, and district granularity, records transactions and refunds, and manages products and customers, while the broader platform handles registrations, nexus monitoring, filing, and remittance. Not to be confused with Numeral (numeral.io), an unrelated payment-operations company now part of Mambu.
finops:
- has_sources: true
  method: generated
  name: Numeral Finops
  primary_unit: ''
  service_category: Tax and Compliance
  slug: numeral-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numeral.png
layout: provider
modified: '2026-10-06'
name: Numeral
nav: Providers
network: true
overview: 'Numeral publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Customers API, Health API, Products API, and 6 more. Tagged areas include Sales Tax, Tax Compliance, Tax Calculation, E-Commerce, and Software-as-a-Service.


  The Numeral catalog on APIs.io includes 1 Spectral governance ruleset.


  Numeral''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Numeral Plans Pricing
  plan_count: 3
  slug: numeral-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Numeral Rate Limits
  slug: numeral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Numeral API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: numeral-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.95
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
    contract_quality: 48.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/numeral/numeral-2026-08-07T185732.png
security:
- kind: authentication
  name: Numeral Authentication
  slug: numeral-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Numeral Domain Security
  slug: numeral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: numeral
tags:
- Sales Tax
- Tax Compliance
- Tax Calculation
- E-Commerce
- Software-as-a-Service
- Tax
website: https://www.numeral.com/
---
