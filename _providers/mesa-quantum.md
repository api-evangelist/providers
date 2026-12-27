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
api_count: 1
apis:
- description: Mesa Quantum provides quantum sensor capabilities but does not publish a public machine‑readable API specification. The website lists product and capability information but no developer portal or Open
  name: Mesa Quantum API
  slug: mesa-quantum-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Newsroom
  url: https://mesaquantum.com/news/
- group: other
  href: https://artifacts.apis.io/mesa-quantum/hosts/mesa-quantum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mesa-quantum-hosts.yml
- group: other
  href: https://artifacts.apis.io/mesa-quantum/vendors/mesa-quantum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mesa-quantum-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mesa-quantum/security/mesa-quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesa-quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mesaquantum.com
coverage:
  checked: '2026-12-15'
  detail: The site provides product information but no developer portal, API documentation, or machine‑readable specification.
  evidence:
  - status: 200
    url: https://mesaquantum.com/
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Mesa Quantum develops chip-scale quantum sensors that provide precise timing, navigation, and magnetic field detection for a wide range of applications, from aerospace and defense to infrastructure monitoring. Their products include atomic clocks, VCSELs, and magnetometers designed for deployment in GPS‑denied environments, underwater, and other challenging conditions. The company emphasizes secure supply chains and mass‑manufacturable technology to make quantum sensing ubiquitous across industries.
image: https://mesaquantum.com/images/OG-image.png
layout: provider
modified: '2026-12-15'
name: Mesa Quantum
nav: Providers
network: true
overview: Mesa Quantum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum, Sensors, Timing, and Navigation.
random_paper: 6
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 1.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Mesa Quantum Domain Security
  slug: mesa-quantum-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mesa-quantum
tags:
- Company
- Quantum
- Sensors
- Timing
- Navigation
- Infrastructure
website: https://mesaquantum.com
---
