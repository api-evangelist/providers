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
api_count: 1
apis:
- description: API reference not publicly documented; no machine-readable contract discovered.
  name: Circuit Mind API
  slug: circuit-mind-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/circuit-mind/security/circuit-mind-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/circuit-mind-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/circuit-mind/well-known/circuit-mind-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/circuit-mind-security.txt
- group: auth
  href: https://artifacts.apis.io/circuit-mind/well-known/circuit-mind-circuitmind-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/circuit-mind-circuitmind-security.txt
- group: agent
  href: https://artifacts.apis.io/circuit-mind/well-known/circuit-mind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/circuit-mind-well-known.yml
- group: other
  href: https://artifacts.apis.io/circuit-mind/hosts/circuit-mind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circuit-mind-hosts.yml
- group: other
  href: https://artifacts.apis.io/circuit-mind/vendors/circuit-mind-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circuit-mind-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.circuitmind.io/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/circuit-mind/security/circuit-mind-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/circuit-mind-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/circuit-mind/security/circuit-mind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circuit-mind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.circuitmind.io
created: '2026-12-14'
description: Circuit Mind provides AI-driven tools for electronics design and verification, enabling engineers to generate, validate, and optimize hardware schematics within their ECAD environments. Leveraging provable accuracy validated by Los Alamos National Laboratory, the platform accelerates design cycles, reduces errors, and supports advanced verification workflows. The company targets semiconductor designers, hardware startups, and large electronics manufacturers seeking to integrate AI into their design pipelines.
image: https://cdn.prod.website-files.com/6ac5085c2912abfa6f0f9a06/6acea452c9fae4bf59470b98_Frame%201618874307.png
layout: provider
modified: '2026-12-14'
name: Circuit Mind
nav: Providers
network: true
overview: Circuit Mind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Electronics Design, Verification, and Hardware.
random_paper: 24
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Circuit Mind Domain Security
  slug: circuit-mind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Circuit Mind Vulnerability Disclosure
  slug: circuit-mind-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: circuit-mind
tags:
- Company
- Artificial Intelligence
- Electronics Design
- Verification
- Hardware
website: https://www.circuitmind.io
---
