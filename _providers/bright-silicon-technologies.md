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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bright-silicon-technologies/security/bright-silicon-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-silicon-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bright-si-tech.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bright-silicon-technologies/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/BrightSiTech
- group: other
  title: ''
  type: Email
  url: mailto:Contact@Bright-Si-Tech.com
coverage:
  checked: '2026-08-08'
  detail: Bright Silicon sells a silicon micromirror chip and optical terminals, not software — its entire site is a single-route base44 SPA whose JavaScript bundle contains only Home, About, Technology, Team, Careers and Contact pages, with no developer, API, SDK or docs page anywhere in it.
  evidence:
  - status: 200
    url: https://www.bright-si-tech.com/
  - status: 404
    url: https://www.bright-si-tech.com/openapi.json
  - status: 404
    url: https://www.bright-si-tech.com/.well-known/agent-card.json
  - status: 525
    url: https://docs.bright-si-tech.com/
  reason: not-a-software-company
  state: none
created: '2026-08-08'
description: Bright Silicon Technologies is a Pleasanton, California photonics and semiconductor company, founded in 2020 out of work at Lawrence Livermore National Laboratory, that builds solid-state optical beam control. Its Lightfield Directing Array (LDA) is a chip-scale segmented micromirror array — described by the company as "400 micro-gimbals on a chip" — that steers light with no moving parts, offering a plus-or-minus 30 degree optical field of regard at sub-microradian precision, a 350k degrees/second slew rate and 100ns settling time. The company positions the LDA as a replacement for bulky mechanical gimbals and conventional MEMS mirrors in free-space optical communication terminals, LIDAR, counter-UAS tracking, adaptive optics and metal 3D printing. The product is silicon and optical hardware sold to aerospace, defense and datacenter customers; the company publishes no public developer program, API, or SDK.
image: https://media.base44.com/images/public/69f2bc7be8bc1a13a0f66e49/68798cfdb_Bright_Logo_20.png
layout: provider
modified: '2026-08-08'
name: Bright Silicon Technologies
nav: Providers
network: true
overview: Bright Silicon Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Semiconductors, Optical Communications, and Beam Steering.
random_paper: 7
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bright-silicon-technologies/bright-silicon-technologies-2026-09-02T144947.png
security:
- kind: domain-security
  name: Bright Silicon Technologies Domain Security
  slug: bright-silicon-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bright-silicon-technologies
tags:
- Company
- Photonics
- Semiconductors
- Optical Communications
- Beam Steering
- MEMS
- LiDAR
- Hardware
- Aerospace and Defense
website: https://www.bright-si-tech.com/
---
