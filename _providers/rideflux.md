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
    agentic_commerce: false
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/rideflux/hosts/rideflux-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rideflux-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rideflux.com/terms
- group: company
  title: ''
  type: Newsroom
  url: https://rideflux.com/newsroom
- group: auth
  href: https://artifacts.apis.io/rideflux/security/rideflux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rideflux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rideflux.com
coverage:
  checked: '2026-12-20'
  detail: The provider's website and API host return 404 for common OpenAPI URLs and no machine‑readable spec was found.
  evidence:
  - status: 404
    url: https://rideflux.com/openapi.json
  - status: unreachable
    url: https://api.rideflux.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RideFlux is an autonomous driving AI software company focused on creating safer and freer mobility for tomorrow. It offers the RideFlux Driver™ platform, safety technology with 360° detection, multi-sensor operation in adverse conditions, and fleet learning. The company is headquartered in Jeju and Seoul, Korea, and provides solutions for autonomous vehicle services, safety, and business integration.
image: https://framerusercontent.com/images/iELcZDTeHnAImN01yBG5UdESTI.png
layout: provider
modified: '2026-12-20'
name: RideFlux
nav: Providers
network: true
overview: RideFlux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Driving, Artificial Intelligence, Mobility, Safety, and South Korea.
random_paper: 27
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RideFlux Domain Security
  slug: rideflux-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rideflux
tags:
- Autonomous Driving
- Artificial Intelligence
- Mobility
- Safety
- South Korea
- Company
website: https://rideflux.com
---
