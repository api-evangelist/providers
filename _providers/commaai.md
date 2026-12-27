---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The comma connect API is a JWT-authenticated REST API for comma / openpilot users and devices. It exposes the authenticated user profile and device list, per-device operations (info, location, stats, '
  name: comma connect API
  slug: comma-connect-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.comma.ai/feed.xml
- group: auth
  href: https://artifacts.apis.io/commaai/security/commaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commaai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.comma.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.comma.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.comma.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://comma.ai/setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commaai
- group: company
  title: ''
  type: Blog
  url: https://blog.comma.ai
- group: operate
  title: ''
  type: Support
  url: https://comma.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://comma.ai/shop
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comma.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comma.ai/terms
- group: start
  title: ''
  type: Login
  url: https://connect.comma.ai
- group: company
  title: ''
  type: Website
  url: https://comma.ai
- group: auth
  href: https://artifacts.apis.io/commaai/authentication/commaai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commaai-authentication.yml
- group: design
  href: https://artifacts.apis.io/commaai/conventions/commaai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commaai-conventions.yml
- group: design
  href: https://artifacts.apis.io/commaai/lifecycle/commaai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commaai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commaai/data-model/commaai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commaai-data-model.yml
- group: design
  href: https://artifacts.apis.io/commaai/conformance/commaai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commaai-conformance.yml
- group: operate
  href: https://artifacts.apis.io/commaai/changelog/commaai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/commaai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/commaai/mcp/commaai-mcp.yml
  title: comma connect (candidate)
  type: X-MCPServerCandidate
  url: mcp/commaai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commaai/llms/commaai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commaai-llms.txt
- group: build
  href: https://artifacts.apis.io/commaai/packages/commaai-packages.yml
  title: ''
  type: Packages
  url: packages/commaai-packages.yml
- group: build
  href: https://artifacts.apis.io/commaai/packages/commaai-packages.yml
  title: ''
  type: SDKs
  url: packages/commaai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/commaai/terms/commaai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commaai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commaai/privacy/commaai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commaai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commaai/eligibility/commaai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commaai-eligibility.yml
created: '2026-07-17'
description: Comma.ai builds openpilot, an open-source driver-assistance / robotics operating system that runs on comma hardware (comma 3X, comma four) and upgrades adaptive cruise control and lane centering on 300+ supported cars. Alongside the open-source stack, comma operates the comma connect cloud platform and a documented JWT-authenticated REST API (api.commadotai.com) that exposes device management, driving routes and segments, video and log access, real-time device communication via athena, comma prime billing, and turn-by-turn navigation. Backed by a16z, comma also publishes large open driving datasets (comma2k19, commaVQ) and the opendbc "Python API for your car." This profile catalogs comma's public developer surface for the API Evangelist network.
image: https://github.com/commaai.png
layout: provider
modified: '2026-10-06'
name: Comma.ai
nav: Providers
network: true
overview: 'Comma.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Self-Driving, Robotics, and Artificial Intelligence.


  Comma.ai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 20 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 32.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.91
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 32.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commaai/commaai-2026-07-25T210118.png
security:
- kind: authentication
  name: Comma.ai Authentication
  slug: commaai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Comma.ai Domain Security
  slug: commaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commaai
tags:
- Company
- Automotive
- Self-Driving
- Robotics
- Artificial Intelligence
- Machine Learning
- Open Source
- Connected Vehicles
- Telematics
- Developer API
website: https://comma.ai
---
