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
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/corpowerocean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/corpowerocean/llms/corpowerocean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corpowerocean-llms.txt
- group: agent
  href: https://artifacts.apis.io/corpowerocean/well-known/corpowerocean-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corpowerocean-well-known.yml
- group: other
  href: https://artifacts.apis.io/corpowerocean/hosts/corpowerocean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corpowerocean-hosts.yml
- group: other
  href: https://artifacts.apis.io/corpowerocean/vendors/corpowerocean-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corpowerocean-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corpowerocean/security/corpowerocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corpowerocean-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corpowerocean.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://corpowerocean.com
  - status: 403
    url: https://equityzen.com/company/corpowerocean
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: CorPower Ocean AB is a wave energy technology company headquartered in Stockholm, Sweden. It develops modular wave energy converters that deliver up to five times more energy per equipment compared to conventional solutions. The company offers services from opportunity assessment to project delivery, and operates globally with offices in Oslo, Viana do Castelo, and Stromness. Its patented WaveSpring technology uses air pressure to improve buoy efficiency and resilience in harsh ocean conditions, aiming to provide clean, firm renewable power at scale.
image: https://corpowerocean.com/wp-content/uploads/2026/03/corpower-ocean-c5-wave-energy-converter-ocean-deployment.jpg
layout: provider
modified: '2026-10-11'
name: Corpowerocean
nav: Providers
network: true
overview: Corpowerocean is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Wave Power, Renewables, and Technology.
random_paper: 39
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 13.2
      score: 7.5
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 5.9
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corpowerocean/corpowerocean-2026-11-03T125349.png
security:
- kind: domain-security
  name: Corpowerocean Domain Security
  slug: corpowerocean-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: corpowerocean
tags:
- Company
- Energy
- Wave Power
- Renewables
- Technology
website: https://corpowerocean.com
---
