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
  href: https://artifacts.apis.io/venus-aerospace/security/venus-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venus-aerospace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/venus-aerospace/llms/venus-aerospace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venus-aerospace-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.venusaero.com/
- group: other
  title: Rotating Detonation Rocket Engine (RDRE)
  type: Product
  url: https://www.venusaero.com/rdre
- group: other
  title: Venus Detonation Ramjet (VDR)
  type: Product
  url: https://www.venusaero.com/vdr
- group: other
  title: ''
  type: Team
  url: https://www.venusaero.com/team
- group: company
  title: ''
  type: Careers
  url: https://www.venusaero.com/careers
- group: company
  title: ''
  type: Investors
  url: https://www.venusaero.com/investors
- group: company
  title: ''
  type: Newsroom
  url: https://www.venusaero.com/newsroom
- group: operate
  title: ''
  type: Contact
  url: https://www.venusaero.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venusaero/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/VenusAerospace
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/venusaero/
coverage:
  checked: '2026-08-05'
  detail: Venus Aerospace builds rocket engines, not software — venusaero.com is a seven-page Webflow marketing site (RDRE, VDR, team, investors, newsroom, careers, contact) where /developers, /api, /docs, /openapi.json and /llms.txt all return a real 404, every /.well-known/* path returns "Invalid .well-known request", and api./docs./developer.venusaero.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://www.venusaero.com/developers
  - status: 404
    url: https://www.venusaero.com/openapi.json
  - status: 404
    url: https://www.venusaero.com/llms.txt
  - status: 404
    url: https://www.venusaero.com/.well-known/agent-card.json
  - status: 404
    url: https://www.venusaero.com/.well-known/security.txt
  - status: 200
    url: https://www.venusaero.com/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Venus Aerospace is a propulsion company building the Venus Rotating Detonation Rocket Engine (RDRE) and the Venus Detonation Ramjet (VDR), a hybrid that pairs the RDRE with air-breathing ramjet technology to carry a vehicle from takeoff through hypersonic cruise on a single engine. The company positions detonation-based propulsion — supersonic detonation waves propagating around an annular combustor rather than conventional subsonic combustion — for defense munitions and uncrewed systems, space upper stages, orbital transfer vehicles and landers, and commercial high-speed flight. Venus Aerospace is a hardware and flight-test organization: it publishes a public marketing site covering the RDRE, the VDR, its team, investors and newsroom, but no developer program, API, SDK or machine-readable specification of any kind.'
image: https://cdn.prod.website-files.com/689185f14513f9a00c297276/6896545ad4a23ab7d7b49564_Frame%2067.png
layout: provider
modified: '2026-08-05'
name: Venus Aerospace
nav: Providers
network: true
overview: Venus Aerospace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Propulsion, Hypersonics, and Rocket Engines.
random_paper: 33
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/venus-aerospace/venus-aerospace-2026-09-02T165651.png
security:
- kind: domain-security
  name: Venus Aerospace Domain Security
  slug: venus-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: venus-aerospace
tags:
- Company
- Aerospace
- Propulsion
- Hypersonics
- Rocket Engines
- Defense
- Space
website: https://www.venusaero.com/
---
