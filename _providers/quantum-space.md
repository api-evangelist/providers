---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quantum-space/plans/quantum-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantum-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quantum-space/rate-limits/quantum-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantum-space-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/quantum-space/security/quantum-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantum-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quantumspaceinc.com/
- group: company
  title: ''
  type: About
  url: https://www.quantumspaceinc.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.quantumspaceinc.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.quantumspaceinc.com/updates
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/quantumspacellc
- group: company
  title: ''
  type: Investors
  url: https://investors.quantumspace.us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantumspace-us
- group: agent
  href: https://artifacts.apis.io/quantum-space/llms/quantum-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantum-space-llms.txt
coverage:
  checked: '2026-08-26'
  detail: Quantum Space manufactures Ranger spacecraft and sells missions through defense contract vehicles, so there is no product an API could front — every OpenAPI, GraphQL, MCP and /.well-known/ probe on both of its hosts returned 404 and its api./docs./developer. subdomains are NXDOMAIN.
  evidence:
  - status: 404
    url: https://www.quantumspaceinc.com/openapi.json
  - status: 404
    url: https://www.quantumspaceinc.com/.well-known/agent-card.json
  - status: 200
    url: https://www.quantumspaceinc.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Quantum Space is a space defense and orbital mobility company headquartered in Rockville, Maryland, building Ranger — a maneuverable spacecraft designed to operate across LEO, MEO, GEO and cislunar orbits. Per the company's own published material, Ranger carries up to 4,000 kg of storable propellant, uses multi-mode chemical and electric propulsion for up to 12 km/s of delta-V, is designed for a 15-year on-station operational life, supports on-orbit refueling in both directions, and exposes a modular five-port payload architecture. The company sells space domain awareness, satellite servicing, satellite life extension and on-orbit refueling to national security, civil and commercial customers, with engineering in Rockville, propulsion and integration in Hawthorne, California and Huntsville, Alabama, and spacecraft production in Tulsa, Oklahoma. Leadership includes CEO Jim Bridenstine (former NASA Administrator), Executive Chairman Kam Ghaffarian and President Kerry Wisnosky.
  Quantum Space publishes no public developer program, API reference or machine-readable API contract; the only machine-readable artifact served from its own hosts is an llms.txt at the website root.
image: https://cdn.prod.website-files.com/69f390c049b974c2b472c40d/69f80fb70fcbd647826bf04b_1200x630%20Quantum.png
layout: provider
modified: '2026-08-26'
name: Quantum Space
nav: Providers
network: true
overview: 'Quantum Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Space, Aerospace, Defense, Satellite, and Spacecraft.


  Quantum Space''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Quantum Space Plans Pricing
  plan_count: 0
  slug: quantum-space-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Quantum Space Rate Limits
  slug: quantum-space-rate-limits
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quantum-space/quantum-space-2026-09-02T152625.png
security:
- kind: domain-security
  name: Quantum Space Domain Security
  slug: quantum-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantum-space
tags:
- Space
- Aerospace
- Defense
- Satellite
- Spacecraft
- Orbital Mobility
- National Security
- Space Domain Awareness
- Company
website: https://www.quantumspaceinc.com/
---
