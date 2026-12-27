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
  href: https://artifacts.apis.io/astra-space/security/astra-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astra-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://astra.com/
- group: company
  title: ''
  type: About
  url: https://astra.com/about
- group: company
  title: ''
  type: Blog
  url: https://astra.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astra.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://astra.com/contact
- group: company
  title: ''
  type: Careers
  url: https://astra.com/careers
- group: agent
  href: https://artifacts.apis.io/astra-space/llms/astra-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astra-space-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/astra-space_stock/
- group: other
  href: https://artifacts.apis.io/astra-space/privacy/astra-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astra-space-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Astra builds launch vehicles and Hall-effect satellite thrusters, not software — astra.com is a Webflow marketing site whose own llms.txt indexes every page it publishes and names no developer, API, or documentation resource, docs.astra.com is an unconfigured Apache "It works!" default page behind an invalid certificate, and the Astra-Space GitHub org holds zero public repositories.
  evidence:
  - status: 200
    url: https://astra.com/llms.txt
  - status: 404
    url: https://astra.com/developers
  - status: 404
    url: https://astra.com/docs
  - status: 404
    url: https://astra.com/openapi.json
  - status: 404
    url: https://astra.com/.well-known/agent-card.json
  - status: 200
    url: https://docs.astra.com/
  - status: 200
    url: https://api.github.com/orgs/Astra-Space/repos
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Astra is a commercial space company providing dedicated small satellite launch services and flight-proven electric propulsion systems. Founded in 2016 and headquartered in Alameda, California, Astra sells two products: Launch Services on Rocket 4 — targeting roughly 600 kg to low Earth orbit at a weekly cadence — and the Astra Spacecraft Engine, a flight-proven Hall-effect electric propulsion system sold in single- and multi-thruster configurations for satellite constellations. Astra became the fastest privately funded U.S. company to reach orbit in 2021 and returned to private ownership in July 2024. Astra publishes no public developer API, SDK, or machine-readable specification; its buyer-facing surface is a set of launch-services and spacecraft-engine inquiry forms alongside a published Rocket 4 Payload User''s Guide and engine data sheet.'
image: https://cdn.prod.website-files.com/6939ba79cc2078e5f2e84582/6967ec5d0af94e30264c8800_astra-launch.jpeg
layout: provider
modified: '2026-08-06'
name: Astra Space
nav: Providers
network: true
overview: 'Astra Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Satellite, and Launch Services.


  Astra Space''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astra-space/astra-space-2026-08-07T161829.png
security:
- kind: domain-security
  name: Astra Space Domain Security
  slug: astra-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astra-space
tags:
- Company
- Space
- Aerospace
- Satellite
- Launch Services
- Electric Propulsion
- Manufacturing
- Defense
website: https://astra.com/
---
