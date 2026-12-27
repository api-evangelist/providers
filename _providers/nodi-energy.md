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
  href: https://artifacts.apis.io/nodi-energy/hosts/nodi-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nodi-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/nodi-energy/integrations/nodi-energy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nodi-energy-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/nodi-energy/security/nodi-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodi-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nodienergy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nodienergy.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.nodienergy.com/get-nodi
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/pwrmx
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/nodi.energy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nodienergy.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: NODI Energy (operated by PowerMatrix Technology Limited, company no. 16411726, 2 Bocking Street, London E8 4RU) is a UK, Y Combinator-backed startup building a plug-in LFP smart home and small-business battery and a distributed Virtual Power Plant (VPP) network. The system charges when electricity is cheap, discharges when prices are high, and aggregates spare battery capacity to deliver demand response, local flexibility and grid-connection headroom for residential customers, small businesses and AI data centres.
image: https://framerusercontent.com/images/sxAKGuEyk7ajskok9MFaJQXJAs8.png
layout: provider
modified: '2026-12-24'
name: NODI Energy
nav: Providers
network: true
overview: 'NODI Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Battery Storage, Virtual Power Plant, and Grid Flexibility.


  NODI Energy''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NODI Energy Domain Security
  slug: nodi-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nodi-energy
tags:
- Company
- Energy
- Battery Storage
- Virtual Power Plant
- Grid Flexibility
- Demand Response
- Home Energy
- Smart Battery
- LFP
website: https://www.nodienergy.com
---
