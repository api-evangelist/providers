---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/golfforever/llms/golfforever-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golfforever-llms.txt
- group: agent
  href: https://artifacts.apis.io/golfforever/well-known/golfforever-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/golfforever-well-known.yml
- group: other
  href: https://artifacts.apis.io/golfforever/hosts/golfforever-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golfforever-hosts.yml
- group: other
  href: https://artifacts.apis.io/golfforever/vendors/golfforever-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golfforever-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.golfforever.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://shop.golfforever.com/pages/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.golfforever.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://shop.golfforever.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://golfforever.com/team
- group: auth
  href: https://artifacts.apis.io/golfforever/security/golfforever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golfforever-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://golfforever.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL schema, gRPC or WSDL contracts were discoverable despite probing known hosts.
  evidence:
  - status: 404
    url: https://shop.golfforever.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GolfForever provides golf fitness training systems and equipment aimed at improving golfers’ strength, mobility, and swing consistency. Founded in 2019 by Dr. Jeremy James, the company offers personalized membership programs, swing trainer devices, and a mobile app delivering workouts and education. Their mission is to help golfers play without limits, preventing pain and injury while enhancing performance for life.
image: https://golfforever.com/images/gf-logo.png
layout: provider
modified: '2026-12-02'
name: GolfForever
nav: Providers
network: true
overview: 'GolfForever is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, Fitness, Sports, Training, and Equipment.


  GolfForever''s developer surface includes support and 10 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/golfforever/golfforever-2026-12-08T212819.png
security:
- kind: domain-security
  name: GolfForever Domain Security
  slug: golfforever-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: golfforever
tags:
- Golf
- Fitness
- Sports
- Training
- Equipment
website: https://golfforever.com
---
