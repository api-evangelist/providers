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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/inversion/security/inversion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inversion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inversionspace.com
- group: company
  title: ''
  type: Blog
  url: https://www.inversionspace.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inversion-space
- group: company
  title: ''
  type: Twitter
  url: https://x.com/InversionSpace
created: '2026-07-17'
description: Inversion is a Los Angeles-based aerospace and defense company founded in 2021 by Austin Briggs and Justin Fiaschetti, building a new class of highly maneuverable reentry vehicles. Its flagship Arc is an autonomous, reusable, low-cost space-based delivery vehicle designed to store cargo in orbit and deliver it with precision to anywhere on Earth in under an hour, descending under parachutes using non-toxic propellants so crews can approach it immediately on landing. The company also develops hypersonics and space-based interceptor technology and flew its first reentry capsule, Ray, as an early technical demonstrator. Inversion has raised roughly $54M to date, including a $44M Series A led by Spark Capital and Adjacent with participation from Lockheed Martin Ventures, Kindred Ventures, and Y Combinator. It does not currently publish a public developer API; this profile tracks the company for the API Evangelist network.
image: https://cdn.sanity.io/images/aqhlygr6/production/6fa855806fd19d1b44b1fa53114264a8f310ddc5-3840x2160.jpg
layout: provider
modified: '2026-07-19'
name: Inversion
nav: Providers
network: true
overview: 'Inversion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Defense, Space, and Reentry Vehicles.


  Inversion''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.68
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inversion/inversion-2026-10-11T105822.png
security:
- kind: domain-security
  name: Inversion Domain Security
  slug: inversion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inversion
tags:
- Company
- Aerospace
- Defense
- Space
- Reentry Vehicles
- Cargo Delivery
- Hypersonics
- National Security
- Spacecraft
website: https://www.inversionspace.com
---
