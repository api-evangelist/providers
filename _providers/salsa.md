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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Salsa Agentic Access
  operation_count: 42
  slug: salsa-agentic-access
  summary_line: 42 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Employer (company) entities and configuration.
  name: Salsa Companies API
  slug: salsa-companies-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: User tokens, hosted onboarding, and mock onboarding.
  name: Salsa Onboarding & Sessions API
  slug: salsa-onboarding-sessions-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Worker pay groups and work weeks.
  name: Salsa Pay Schedules API
  slug: salsa-pay-schedules-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Individual worker payments and disbursements.
  name: Salsa Payments API
  slug: salsa-payments-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Payroll runs and reports.
  name: Salsa Payrolls API
  slug: salsa-payrolls-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Employer and worker tax setup.
  name: Salsa Tax API
  slug: salsa-tax-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Webhook endpoint management.
  name: Salsa Webhooks API
  slug: salsa-webhooks-api
- baseURL: https://api.salsa.dev/api/rest/v1
  baseurl_source: declared
  description: Employees and contractors.
  name: Salsa Workers API
  slug: salsa-workers-api
artifact_total: 24
collections:
- collection_type: open
  name: Salsa Payroll Companies API
  slug: open-salsa-companies-api
- collection_type: open
  name: Salsa Payroll Companies Onboarding & Sessions API
  slug: open-salsa-onboarding-sessions-api
- collection_type: open
  name: Salsa Payroll Companies Pay Schedules API
  slug: open-salsa-pay-schedules-api
- collection_type: open
  name: Salsa Payroll Companies Payments API
  slug: open-salsa-payments-api
- collection_type: open
  name: Salsa Payroll Companies Payrolls API
  slug: open-salsa-payrolls-api
- collection_type: open
  name: Salsa Payroll Companies Tax API
  slug: open-salsa-tax-api
- collection_type: open
  name: Salsa Payroll Companies Webhooks API
  slug: open-salsa-webhooks-api
- collection_type: open
  name: Salsa Payroll Companies Workers API
  slug: open-salsa-workers-api
- collection_type: open
  name: Salsa Payroll API
  slug: open-salsa
common:
- group: other
  href: https://artifacts.apis.io/salsa/capabilities/salsa-capability-edges.yml
  title: Salsa Business Capability Map
  type: CapabilityMap
  url: capabilities/salsa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/salsa/agentic-access/salsa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salsa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salsa/security/salsa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salsa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salsa/authentication/salsa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salsa-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salsa-payroll
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salsa-dev
- group: company
  title: ''
  type: Website
  url: https://www.salsa.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salsa.dev/
- group: commercial
  href: https://artifacts.apis.io/salsa/plans/salsa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salsa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salsa/rate-limits/salsa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salsa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salsa/finops/salsa-finops.yml
  title: ''
  type: FinOps
  url: finops/salsa-finops.yml
created: '2026-07-01'
description: Salsa is embedded payroll infrastructure that lets SaaS platforms add native, multi-country (US and Canada) payroll to their products through REST and GraphQL APIs, embeddable UI components (Salsa Express), and real-time webhooks. Partner platforms provision employers and workers, run payroll, disburse worker payments, and handle tax setup and filings without leaving their own app. API access is partner-gated - Salsa issues sandbox and production Bearer API keys to approved platform partners.
finops:
- has_sources: true
  method: generated
  name: Salsa Finops
  primary_unit: ''
  service_category: Payroll and Embedded Finance
  slug: salsa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salsa.png
layout: provider
modified: '2026-07-01'
name: Salsa
nav: Providers
network: true
overview: 'Salsa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Companies API, Onboarding & Sessions API, Pay Schedules API, and 5 more. Tagged areas include Payroll, Embedded Finance, Payroll as a Service, Fintech, and Payments.


  The Salsa catalog on APIs.io includes 1 Spectral governance ruleset.


  Salsa''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Salsa Plans Pricing
  plan_count: 3
  slug: salsa-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Salsa Rate Limits
  slug: salsa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Salsa API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: salsa-rules
score:
  band: emerging
  composite: 25.8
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
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
screenshot: https://apis.io/screenshots/salsa/salsa-2026-09-02T154329.png
security:
- kind: authentication
  name: Salsa Authentication
  slug: salsa-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Salsa Domain Security
  slug: salsa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salsa
tags:
- Payroll
- Embedded Finance
- Payroll as a Service
- Fintech
- Payments
- Human Resources
- Tax
- Multi-Country
website: https://www.salsa.dev/
---
