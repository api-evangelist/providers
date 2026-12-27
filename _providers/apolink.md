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
- group: other
  href: https://artifacts.apis.io/apolink/hosts/apolink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apolink-hosts.yml
- group: other
  href: https://artifacts.apis.io/apolink/vendors/apolink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apolink-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apolink/security/apolink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apolink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apolink.space
- group: company
  title: ''
  type: Newsroom
  url: https://apolink.space/news
- group: company
  title: ''
  type: Careers
  url: https://apolink.space/careers
- group: operate
  title: ''
  type: Contact
  url: https://apolink.space/contact
- group: other
  title: ''
  type: X
  url: https://x.com/apolinkHQ
coverage:
  checked: '2026-12-09'
  detail: Apolink sells satellite relay connectivity through contact and program-briefing forms; apolink.space and federal.apolink.com carry no developer docs, API reference or contract, /openapi.json 404s and api.apolink.space does not resolve.
  evidence:
  - status: 200
    url: https://apolink.space/capabilities
  - status: 404
    url: https://apolink.space/openapi.json
  - status: 200
    url: https://federal.apolink.com/
  - status: 0
    url: https://api.apolink.space/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Apolink (operated by OrbitalNerds, Inc., Palo Alto, CA) is building a hybrid RF-optical data relay network in low Earth orbit that gives LEO satellites persistent, low-latency, two-way connectivity through the S-band and X-band radios they already fly, carrying data relay to relay over optical crosslinks so operators are not left waiting for the next ground-station pass. It serves Earth observation, wildfire detection, disaster response, resilient TT&C, fleet operations and, through Apolink Federal, Inc., U.S. defense, intelligence and civil space missions. Apolink publishes no public developer program or software API.
image: https://apolink.space/og.jpg?v=1
layout: provider
modified: '2026-12-09'
name: Apolink
nav: Providers
network: true
overview: Apolink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, Space, Satellite Communications, and Data-Relay.
random_paper: 30
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.4
      score: 1.0
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 2.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Apolink Domain Security
  slug: apolink-domain-security
  summary_line: TLSv1.3
slug: apolink
tags:
- Company
- Satellite
- Space
- Satellite Communications
- Data-Relay
- Low Earth Orbit
- Telecommunications
website: https://apolink.space
---
