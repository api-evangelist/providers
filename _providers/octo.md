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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Open Connectivity for Tours, Activities, and Attractions Agentic Access
  operation_count: 12
  slug: octo-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.example.com/octo
  baseurl_source: spec
  description: The Availability API from Open Connectivity for Tours, Activities, and Attractions — 2 operation(s) for availability.
  name: Open Connectivity for Tours, Activities, and Attractions Availability API
  slug: octo-availability-api
- baseURL: https://api.example.com/octo
  baseurl_source: spec
  description: The Bookings API from Open Connectivity for Tours, Activities, and Attractions — 5 operation(s) for bookings.
  name: Open Connectivity for Tours, Activities, and Attractions Bookings API
  slug: octo-bookings-api
- baseURL: https://api.example.com/octo
  baseurl_source: spec
  description: The Products API from Open Connectivity for Tours, Activities, and Attractions — 2 operation(s) for products.
  name: Open Connectivity for Tours, Activities, and Attractions Products API
  slug: octo-products-api
- baseURL: https://api.example.com/octo
  baseurl_source: spec
  description: The Supplier API from Open Connectivity for Tours, Activities, and Attractions — 1 operation(s) for supplier.
  name: Open Connectivity for Tours, Activities, and Attractions Supplier API
  slug: octo-supplier-api
artifact_total: 15
collections:
- collection_type: open
  name: Open Connectivity for Tours, Activities, and Attractions OCTO API Specification Availability API
  slug: open-octo-availability-api
- collection_type: open
  name: Open Connectivity for Tours, Activities, and Attractions OCTO API Specification Availability Bookings API
  slug: open-octo-bookings-api
- collection_type: open
  name: Open Connectivity for Tours, Activities, and Attractions OCTO API Specification Availability Products API
  slug: open-octo-products-api
- collection_type: open
  name: Open Connectivity for Tours, Activities, and Attractions OCTO API Specification Availability Supplier API
  slug: open-octo-supplier-api
common:
- group: commercial
  href: https://artifacts.apis.io/octo/plans/octo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/octo/rate-limits/octo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/octo/finops/octo-finops.yml
  title: ''
  type: FinOps
  url: finops/octo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.octo.travel/
- group: agent
  href: https://artifacts.apis.io/octo/agentic-access/octo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/octo/security/octo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/octo/authentication/octo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OctoConsulting
- group: docs
  title: ''
  type: Documentation
  url: https://docs.octo.travel/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.octo.travel/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.octo.travel/getting-started/authentication
- group: operate
  title: ''
  type: Support
  url: https://docs.octo.travel/getting-started/development-support
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.octo.travel/llms.txt
created: '2024-06-07'
description: OCTO (Open Connectivity for Tours, Activities, and Attractions) is an open standard API specification for the in-destination experiences sector of the travel industry. The standard defines agreed-upon schemas, endpoints, and capabilities commonly needed when connecting platforms, resellers, OTAs, and other technologies in tours, activities, and attractions. OCTO is open source.
finops:
- has_sources: false
  method: generated
  name: Open Connectivity for Tours, Activities, and Attractions Finops
  primary_unit: request
  service_category: API
  slug: octo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octo.png
layout: provider
modified: '2026-05-19'
name: Open Connectivity for Tours, Activities, and Attractions
nav: Providers
network: true
overview: 'Open Connectivity for Tours, Activities, and Attractions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Availability API, Bookings API, Products API, and 1 more. Tagged areas include Activities, Attractions, Open Standard, Tours, and Travel.


  The Open Connectivity for Tours, Activities, and Attractions catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Connectivity for Tours, Activities, and Attractions'' developer surface includes authentication, documentation, getting-started guide, support, and 9 more developer resources.'
plans:
- name: Open Connectivity for Tours, Activities, and Attractions Plans Pricing
  plan_count: 3
  slug: octo-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Open Connectivity for Tours, Activities, and Attractions Rate Limits
  slug: octo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Open Connectivity for Tours, Activities, and Attractions API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: octo-rules
score:
  band: thin
  composite: 30.2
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
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.15
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.5
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/octo/octo-2026-06-20T190610.png
security:
- kind: authentication
  name: Open Connectivity for Tours, Activities, and Attractions Authentication
  slug: octo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open Connectivity for Tours, Activities, and Attractions Domain Security
  slug: octo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: octo
tags:
- Activities
- Attractions
- Open Standard
- Tours
- Travel
website: https://www.octo.travel/
---
