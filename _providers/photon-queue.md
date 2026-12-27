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
- group: agent
  href: https://artifacts.apis.io/photon-queue/llms/photon-queue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photon-queue-llms.txt
- group: other
  href: https://artifacts.apis.io/photon-queue/hosts/photon-queue-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photon-queue-hosts.yml
- group: auth
  href: https://artifacts.apis.io/photon-queue/security/photon-queue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photon-queue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photonqueue.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photonqueue.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/photon-queue/
- group: company
  title: ''
  type: Careers
  url: https://photonqueue.com/careers/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photonqueue.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Photon Queue sells physical optical delay-line quantum memory devices; its WordPress site (homepage, privacy policy, careers, Yoast llms.txt and sitemap) carries no developer docs, API reference, SDK or contract, and api.photonqueue.com does not resolve.
  evidence:
  - status: 200
    url: https://photonqueue.com/
  - status: 200
    url: https://photonqueue.com/llms.txt
  - status: 200
    url: https://photonqueue.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Photon Queue is a quantum hardware startup, co-founded by Nathan Arnold (CEO) and Kelsey Ortiz (CTO), both from the University of Illinois Urbana-Champaign, that calls itself "The Quantum Memory Company". It builds compact, room-temperature optical delay-line quantum memories that store, synchronize and release photons for configurable multiplexing, photon buffering and qubit conversion between polarization and time-bin encodings. It sells physical devices to quantum labs and companies and publishes no developer API, SDK or machine-readable contract.
image: https://photonqueue.com/wp-content/uploads/2026/07/Open-Graph-Image.jpg
layout: provider
modified: '2026-12-23'
name: Photon Queue
nav: Providers
network: true
overview: Photon Queue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Photonics, Quantum Memory, and Hardware.
random_paper: 18
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Photon Queue Domain Security
  slug: photon-queue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: photon-queue
tags:
- Company
- Quantum Computing
- Photonics
- Quantum Memory
- Hardware
- Deep Tech
website: https://photonqueue.com/
---
