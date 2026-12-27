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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Platzi Fake Store API Agentic Access
  operation_count: 25
  slug: platzi-fake-store-api-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.escuelajs.co/api/v1
  baseurl_source: declared
  description: The Auth API from Platzi Fake Store API — 3 operation(s) for auth.
  name: Platzi Fake Store API Auth API
  slug: platzi-fake-store-api-auth-api
- baseURL: https://api.escuelajs.co/api/v1
  baseurl_source: declared
  conformant_ops: 4
  description: The Categories API from Platzi Fake Store API — 4 operation(s) for categories.
  name: Platzi Fake Store API Categories API
  slug: platzi-fake-store-api-categories-api
- baseURL: https://api.escuelajs.co/api/v1
  baseurl_source: declared
  description: The Files API from Platzi Fake Store API — 2 operation(s) for files.
  name: Platzi Fake Store API Files API
  slug: platzi-fake-store-api-files-api
- baseURL: https://api.escuelajs.co/api/v1
  baseurl_source: declared
  conformant_ops: 3
  description: The Products API from Platzi Fake Store API — 5 operation(s) for products.
  name: Platzi Fake Store API Products API
  slug: platzi-fake-store-api-products-api
- baseURL: https://api.escuelajs.co/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Users API from Platzi Fake Store API — 3 operation(s) for users.
  name: Platzi Fake Store API Users API
  slug: platzi-fake-store-api-users-api
artifact_total: 18
collections:
- collection_type: open
  name: Platzi Fake Store Auth API
  slug: open-platzi-fake-store-api-auth-api
- collection_type: open
  name: Platzi Fake Store Auth Categories API
  slug: open-platzi-fake-store-api-categories-api
- collection_type: open
  name: Platzi Fake Store Auth Files API
  slug: open-platzi-fake-store-api-files-api
- collection_type: open
  name: Platzi Fake Store Auth Products API
  slug: open-platzi-fake-store-api-products-api
- collection_type: open
  name: Platzi Fake Store Auth Users API
  slug: open-platzi-fake-store-api-users-api
- collection_type: open
  name: Platzi Fake Store API
  slug: open-platzi-fake-store-api
common:
- group: commercial
  href: https://artifacts.apis.io/platzi-fake-store-api/plans/platzi-fake-store-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/platzi-fake-store-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/platzi-fake-store-api/rate-limits/platzi-fake-store-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/platzi-fake-store-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/platzi-fake-store-api/finops/platzi-fake-store-api-finops.yml
  title: ''
  type: FinOps
  url: finops/platzi-fake-store-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/platzi-fake-store-api/agentic-access/platzi-fake-store-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/platzi-fake-store-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/platzi-fake-store-api/security/platzi-fake-store-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platzi-fake-store-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/platzi-fake-store-api/authentication/platzi-fake-store-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/platzi-fake-store-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://api.escuelajs.co/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.escuelajs.co/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PlatziLabs/fake-api-backend
- group: agent
  title: ''
  type: LlmsText
  url: https://platzi.com/llms.txt
created: '2025-02-24'
description: Platzi Fake Store API is a free, fake REST API for prototyping and testing e-commerce or shopping site applications. It exposes products, categories, users, file upload, and JWT-based authentication endpoints with full CRUD support.
finops:
- has_sources: false
  method: generated
  name: Platzi Fake Store API Finops
  primary_unit: request
  service_category: API
  slug: platzi-fake-store-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/platzi-fake-store-api.png
layout: provider
modified: '2026-05-19'
name: Platzi Fake Store API
nav: Providers
network: true
overview: 'Platzi Fake Store API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Categories API, Files API, and 2 more. Tagged areas include E-Commerce, Fake API, JWT, Prototyping, and Sandbox.


  The Platzi Fake Store API catalog on APIs.io includes 1 Spectral governance ruleset.


  Platzi Fake Store API''s developer surface includes authentication, documentation, GitHub presence, and 7 more developer resources.'
plans:
- name: Platzi Fake Store API Plans Pricing
  plan_count: 3
  slug: platzi-fake-store-api-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Platzi Fake Store API Rate Limits
  slug: platzi-fake-store-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Platzi Fake Store API API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: platzi-fake-store-api-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.3
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/platzi-fake-store-api/platzi-fake-store-api-2026-06-20T191758.png
security:
- kind: authentication
  name: Platzi Fake Store API Authentication
  slug: platzi-fake-store-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Platzi Fake Store API Domain Security
  slug: platzi-fake-store-api-domain-security
  summary_line: no transport/DNS hardening detected
slug: platzi-fake-store-api
tags:
- E-Commerce
- Fake API
- JWT
- Prototyping
- Sandbox
- Sample Data
- Testing
website: https://api.escuelajs.co/docs
---
