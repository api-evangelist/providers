---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Blog
  url: https://aicepower.com/updates
- group: auth
  href: https://artifacts.apis.io/aice/security/aice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aicepower.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aice-power
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aice-power
- group: company
  title: ''
  type: Crunchbase
  url: https://www.ycombinator.com/companies/aice
created: '2026-07-17'
description: 'AICE is a defense-technology company building the next generation of underwater defense systems: autonomous swarms of modular marine drones that secure naval assets and coastal infrastructure against evolving underwater threats. Founded in 2026 by former NASA engineer Gregoire Chomette and European Robotics Champion Remi Bouteiller, the company is part of the Y Combinator Spring 2026 batch, is based in the San Francisco Bay Area with hardware manufactured in France, and applies swarm robotics and AI to surveillance, detection, and protection of critical subsea infrastructure. AICE currently ships hardware and does not publish a public API, SDK, or developer platform; this profile tracks the company for the API Evangelist network.'
image: https://bookface-images.s3.amazonaws.com/small_logos/581bc66ce17e1873b4f5c5446cc221ea8275a118.png
layout: provider
modified: '2026-10-06'
name: AICE
nav: Providers
network: true
overview: 'AICE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Robotics, Autonomous Systems, and Maritime.


  AICE''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.85
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aice/aice-2026-07-25T195343.png
security:
- kind: domain-security
  name: AICE Domain Security
  slug: aice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aice
tags:
- Company
- Defense
- Robotics
- Autonomous Systems
- Maritime
- Underwater Drones
- Hardware
- Y Combinator
website: https://aicepower.com
---
