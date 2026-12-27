---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
- baseURL: https://api.usemultiplier.com
  baseurl_source: declared
  description: Token-authenticated synchronization of Multiplier members - employees and contractors - and their profile, employment, and status data with external HRIS platforms. Exposed through Multiplier's integr
  name: Multiplier Members API
  slug: members-api
- baseURL: https://api.usemultiplier.com
  baseurl_source: declared
  description: Employment and contractor agreement data - contract generation, terms, and lifecycle status - made available to integrations. Access is provisioned per account; no open public endpoint reference is pu
  name: Multiplier Contracts API
  slug: contracts-api
- baseURL: https://api.usemultiplier.com
  baseurl_source: declared
  description: 'Multi-country payroll data sync - salary, compensation changes, and payroll runs across 120+ currencies. Surfaced to HRIS integrations (for example the Workday API integration, an alternative to PECI '
  name: Multiplier Payroll API
  slug: payroll-api
- baseURL: https://api.usemultiplier.com
  baseurl_source: declared
  description: Payment and disbursement data for members and contractors. Available to integrations under account-provisioned tokens; no open public endpoint reference is published.
  name: Multiplier Payments API
  slug: payments-api
- baseURL: https://api.usemultiplier.com
  baseurl_source: declared
  description: Leave requests, balances, and regional holiday data with per-country leave policy rules, plus timesheets. Made available to HRIS integrations; no open public endpoint reference is published.
  name: Multiplier Time Off API
  slug: time-off-api
- baseURL: https://api.usemultiplier.com
  baseurl_source: declared
  description: Consolidated invoice and billing data for employment, payroll, and contractor services. Available to integrations under account-provisioned tokens; no open public endpoint reference is published.
  name: Multiplier Invoices API
  slug: invoices-api
artifact_total: 12
collections:
- collection_type: open
  name: Multiplier API
  slug: open-multiplier
common:
- group: company
  title: ''
  type: Blog
  url: https://www.usemultiplier.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.usemultiplier.com/feed
- group: auth
  href: https://artifacts.apis.io/multiplier/security/multiplier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multiplier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/multiplier/authentication/multiplier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/multiplier-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usemultiplier
- group: company
  title: ''
  type: Website
  url: https://www.usemultiplier.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.usemultiplier.com/en/collections/8774534-integrations
- group: commercial
  href: https://artifacts.apis.io/multiplier/plans/multiplier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multiplier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/multiplier/rate-limits/multiplier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/multiplier-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/multiplier/finops/multiplier-finops.yml
  title: ''
  type: FinOps
  url: finops/multiplier-finops.yml
created: '2026-06-21'
description: Multiplier (usemultiplier.com) is a global employment platform offering Employer of Record (EOR), Contractor management, and Global Payroll across 150+ countries. Its API surface is integration-oriented - token-authenticated connections used to sync members (employees and contractors), employment contracts, payroll, payments, time off, and invoices between Multiplier and external HRIS systems such as Workday, HiBob, BambooHR, and Personio. Multiplier does not publish an open, self-serve public REST/GraphQL API reference; API access is provisioned per account via Service User tokens. Not to be confused with unrelated companies named "Multiplier".
finops:
- has_sources: true
  method: generated
  name: Multiplier Finops
  primary_unit: ''
  service_category: Human Resources and Global Employment
  slug: multiplier-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/multiplier.png
layout: provider
modified: '2026-10-06'
name: Multiplier
nav: Providers
network: true
overview: 'Multiplier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Members API, Contracts API, Payroll API, and 3 more. Tagged areas include Employer of Record, Global Employment, Payroll, Human Resources, and Contractors.


  Multiplier''s developer surface includes engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: Multiplier Plans Pricing
  plan_count: 4
  slug: multiplier-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Multiplier Rate Limits
  slug: multiplier-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    base: 22.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 39.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/multiplier/multiplier-2026-08-07T184541.png
security:
- kind: authentication
  name: Multiplier Authentication
  slug: multiplier-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Multiplier Domain Security
  slug: multiplier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: multiplier
tags:
- Employer of Record
- Global Employment
- Payroll
- Human Resources
- Contractors
website: https://www.usemultiplier.com
---
