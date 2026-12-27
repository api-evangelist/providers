---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: GridX Agentic Access
  operation_count: 8
  slug: gridx-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://pge-pe-api.gridx.com/v1
  baseurl_source: declared
  description: The Authentication API from GridX — 1 operation(s) for authentication.
  name: GridX Authentication API
  slug: gridx-authentication-api
- baseURL: https://pge-pe-api.gridx.com/v1
  baseurl_source: declared
  description: The Customer API from GridX — 2 operation(s) for customer.
  name: GridX Customer API
  slug: gridx-customer-api
- baseURL: https://pge-pe-api.gridx.com/v1
  baseurl_source: declared
  description: The OpenADR API from GridX — 2 operation(s) for openadr.
  name: GridX OpenADR API
  slug: gridx-openadr-api
- baseURL: https://pge-pe-api.gridx.com/v1
  baseurl_source: declared
  description: The Pricing API from GridX — 1 operation(s) for pricing.
  name: GridX Pricing API
  slug: gridx-pricing-api
artifact_total: 16
collections:
- collection_type: open
  name: GridX Enterprise Rate Platform Authentication API
  slug: open-gridx-authentication-api
- collection_type: open
  name: GridX Enterprise Rate Platform Authentication Customer API
  slug: open-gridx-customer-api
- collection_type: open
  name: GridX Enterprise Rate Platform Authentication OpenADR API
  slug: open-gridx-openadr-api
- collection_type: open
  name: GridX Enterprise Rate Platform Authentication Pricing API
  slug: open-gridx-pricing-api
- collection_type: open
  name: GridX Enterprise Rate Platform API
  slug: open-gridx
common:
- group: company
  title: ''
  type: Blog
  url: https://gridx.com/blog/
- group: agent
  href: https://artifacts.apis.io/gridx/agentic-access/gridx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gridx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gridx/security/gridx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gridx/authentication/gridx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gridx-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gridx-inc
- group: company
  title: ''
  type: Website
  url: https://www.gridx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-calculate-docs.gridx.com/calculate-apis-gridx-docs/get-pricing
- group: commercial
  href: https://artifacts.apis.io/gridx/plans/gridx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gridx/rate-limits/gridx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gridx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gridx/finops/gridx-finops.yml
  title: ''
  type: FinOps
  url: finops/gridx-finops.yml
created: '2026-06-20'
description: GridX Inc. (Walnut Creek, California) is the Enterprise Rate Platform for modern utilities. Its cloud-based Rate Engine replicates utility billing-system (CIS) bill calculations to design, measure, implement, and bill advanced rates and programs. GridX exposes a partner/enterprise developer API (the Calculate / Empower APIs) for rate calculation, pricing retrieval, customer info/usage, bill and cost analysis, and OpenADR demand-response program subscriptions, currently documented for specific utility deployments (e.g., PG&E, SCE).
finops:
- has_sources: true
  method: generated
  name: GridX Finops
  primary_unit: ''
  service_category: Energy and Utilities Software
  slug: gridx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gridx.png
layout: provider
modified: '2026-10-06'
name: GridX
nav: Providers
network: true
overview: 'GridX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Customer API, OpenADR API, and 1 more. Tagged areas include Energy, Utilities, Rate Engine, Billing, and Rate Analytics.


  The GridX catalog on APIs.io includes 1 Spectral governance ruleset.


  GridX''s developer surface includes engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: GridX Plans Pricing
  plan_count: 1
  slug: gridx-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: GridX Rate Limits
  slug: gridx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: GridX API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: gridx-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gridx/gridx-2026-06-20T182406.png
security:
- kind: authentication
  name: GridX Authentication
  slug: gridx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GridX Domain Security
  slug: gridx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gridx
tags:
- Energy
- Utilities
- Rate Engine
- Billing
- Rate Analytics
website: https://www.gridx.com/
---
