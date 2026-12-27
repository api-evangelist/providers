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
  href: https://artifacts.apis.io/gmr/security/gmr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmr.xyz
- group: other
  title: ''
  type: Email
  url: mailto:info@gmr.xyz
created: '2026-07-17'
description: GMR (General Mining Research) is a crypto and Web3 company backed by Multicoin Capital and tracked in the API Evangelist network. Its public presence is a single-page web application at gmr.xyz identifying it as "General Mining Research" with a general contact at info@gmr.xyz. As of this enrichment pass no public developer portal, API documentation, OpenAPI definition, well-known discovery surface, or SDK/CLI could be found — the only machine-verifiable signal is the domain's TLS/DNS security posture. This profile remains a lead awaiting a published API or developer surface to enrich further.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gmr.png
layout: provider
modified: '2026-07-19'
name: GMR
nav: Providers
network: true
overview: GMR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Mining, Research, and Blockchain.
random_paper: 6
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gmr/gmr-2026-07-25T215943.png
security:
- kind: domain-security
  name: GMR Domain Security
  slug: gmr-domain-security
  summary_line: DNSSEC
slug: gmr
tags:
- Company
- Web3
- Mining
- Research
- Blockchain
website: https://gmr.xyz
---
