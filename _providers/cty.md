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
  - sandbox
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
- description: The Numina Graph API ("Numina-Graph") is a GraphQL API, authenticated with JWT bearer tokens, that exposes Numina's anonymous, aggregated street-activity data. Core objects include Device (a Numina se
  name: Numina Graph API
  slug: numina-graph-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://numina.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.numina.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.numina.co/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.numina.co/
- group: start
  title: ''
  type: SignUp
  url: https://numina.co/api/
- group: operate
  title: ''
  type: Support
  url: https://numina.co/contact-apps/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/numina
- group: auth
  href: https://artifacts.apis.io/cty/authentication/cty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cty-authentication.yml
- group: start
  href: https://artifacts.apis.io/cty/sandbox/cty-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cty-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cty/security/cty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cty-domain-security.yml
created: '2026-07-17'
description: Numina is a New York City-based urban street-intelligence company (founded 2014, backed by 500 Global and SOSV) whose privacy-first, edge-processing computer-vision sensors measure how people, bicycles, and vehicles move through the public right-of-way. Its "Know Your Streets" platform turns anonymous, aggregated activity into multimodal mobility data for urban planners, municipal departments of transportation, and facilities managers, and exposes that data through the Numina Graph GraphQL API and a developer sandbox. (This profile was seeded as a 500 Global portfolio stub under the placeholder label "CTY"; its Website pointer and 500 Global backing identify it as Numina / numina.co.)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cty.png
layout: provider
modified: '2026-07-18'
name: Numina
nav: Providers
network: true
overview: 'Numina is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Urban Planning, Smart Cities, and Computer Vision.


  Numina''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, sandbox, and 3 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cty/cty-2026-07-25T210853.png
security:
- kind: authentication
  name: Numina Authentication
  slug: cty-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Numina Domain Security
  slug: cty-domain-security
  summary_line: no transport/DNS hardening detected
slug: cty
tags:
- Company
- Mobility
- Urban Planning
- Smart Cities
- Computer Vision
- Transportation
- GraphQL
- Sensors
- Street Intelligence
website: https://numina.co
---
