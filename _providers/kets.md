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
  href: https://artifacts.apis.io/kets/hosts/kets-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kets-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kets/security/kets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kets-quantum.com
- group: company
  title: ''
  type: About
  url: https://kets-quantum.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://kets-quantum.com/news-insight/
coverage:
  checked: '2026-12-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.kets-quantum.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: KETS Quantum Security is a Bristol, UK deep-tech company (incorporated 2016) building chip-based quantum-safe encryption and networking hardware. Its product line spans Quantum Key Distribution (QKD), Quantum Random Number Generators (QRNG), and the KETS KORE sub-system, delivering security grounded in the laws of physics rather than computational complexity. KETS technology hardens telecommunications networks, satellite and aerospace communications (including Airbus collaborations), data-center backups, and critical infrastructure control systems against the emerging threat of quantum computing. Backed by European quantum-specialist venture investors including Speedinvest and supported by multiple UK government funding awards, KETS is a hardware and photonics company; it does not currently publish a public API, SDK, or developer portal. This profile was added to the API Evangelist network as a Speedinvest portfolio lead and enriched with identity and domain-security signals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kets.png
layout: provider
modified: '2026-07-19'
name: Kets
nav: Providers
network: true
overview: 'Kets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Security, Cybersecurity, Quantum Key Distribution, and Quantum Random Number Generator.


  Kets'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/kets/kets-2026-07-25T223641.png
security:
- kind: domain-security
  name: Kets Domain Security
  slug: kets-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: kets
tags:
- Company
- Quantum Security
- Cybersecurity
- Quantum Key Distribution
- Quantum Random Number Generator
- Post-Quantum Cryptography
- Encryption
- Photonics
- Hardware
- Deep Tech
website: https://kets-quantum.com
---
