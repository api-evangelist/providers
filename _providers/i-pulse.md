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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/i-pulse/security/i-pulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/i-pulse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ipulse-group.com/
- group: company
  title: ''
  type: About
  url: https://www.ipulse-group.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.ipulse-group.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.ipulse-group.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ipulse-group.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/i-pulse-inc.
- group: agent
  href: https://artifacts.apis.io/i-pulse/llms/i-pulse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/i-pulse-llms.txt
- group: other
  href: https://artifacts.apis.io/i-pulse/privacy/i-pulse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/i-pulse-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: I-Pulse is an industrial pulsed-power hardware and process company (I-ROX comminution, G-Pulse geothermal drilling, Bmax metal forming, CSI capacitors); ipulse-group.com is a WordPress marketing site whose only machine-readable HTTP surface is the stock WordPress REST API at /wp-json/ (340 routes across wp/v2, Elementor, Yoast, HubSpot and Complianz plugin namespaces, zero I-Pulse-authored namespaces), and there is no api./developer./docs. host, no developer portal and no OpenAPI anywhere on the domain.
  evidence:
  - status: 404
    url: https://www.ipulse-group.com/openapi.json
  - status: 404
    url: https://www.ipulse-group.com/.well-known/agent-card.json
  - status: 200
    url: https://www.ipulse-group.com/wp-json/
  - status: 0
    url: https://developer.ipulse-group.com/
  - status: 200
    url: https://www.ipulse-group.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: I-Pulse Inc. is a U.S.-based industrial technology company founded in 2007 by Robert Friedland and Laurent Frescaline that commercializes High Pulsed Power (HPP) — releasing very short, extremely high-power electrical discharges from small amounts of stored energy to generate magnetic forces, shockwaves, electrical arcs and electric fields. I-Pulse holds 55 patents licensed exclusively to its operating businesses across natural-resource transformation (I-ROX rock comminution, I-Mine, iTerra non-chemical weed control, IPW), the energy transition (G-Pulse pulsed-power geothermal drilling, Blue Spark Geothermal), manufacturing (Bmax electromagnetic metal forming and welding, CSI Technologies high-energy capacitors) and R&D (I-Cube, Typhoon). It operates from Albuquerque, New Mexico and Toulouse, France, with offices in Canada, the UK and Singapore, and signed a $250 million CHIPS R&D award with the U.S. Department of Commerce in 2026 for semiconductor and pulsed-power development.
  I-Pulse is a hardware and industrial-process company; it publishes no developer program, API documentation or machine-readable API contract.
image: https://www.ipulse-group.com/wp-content/uploads/2024/05/iPULSE-Logo.png
layout: provider
modified: '2026-08-22'
name: I-Pulse
nav: Providers
network: true
overview: 'I-Pulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Energy, Mining, and Manufacturing.


  I-Pulse''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 13.2
      score: 6.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/i-pulse/i-pulse-2026-09-02T145816.png
security:
- kind: domain-security
  name: I-Pulse Domain Security
  slug: i-pulse-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: i-pulse
tags:
- Company
- Industrial
- Energy
- Mining
- Manufacturing
- Semiconductors
- Geothermal
- Deep Tech
- Pulsed Power
website: https://www.ipulse-group.com/
---
