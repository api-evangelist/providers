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
- description: Public beta API for AI Arena providing aerospace, automotive, and intelligence data.
  name: AI Arena API
  slug: ai-arena-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/ai-arena-ca/conformance/ai-arena-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-arena-ca-conformance.yml
- group: other
  href: https://artifacts.apis.io/ai-arena-ca/hosts/ai-arena-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-arena-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-arena-ca/vendors/ai-arena-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-arena-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ai-arena-ca/security/ai-arena-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-arena-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-arena.ca/
created: '2026-11-01'
description: AI Arena is an independent music discovery platform that hosts AI‑created and artist‑submitted tracks. Users can battle songs head‑to‑head, vote, and climb rankings in real‑time playlists. The service emphasizes exposure for emerging creators, offering blind battles, genre‑based playlists, and live events, while storing only links to externally hosted music.
layout: provider
modified: '2026-11-01'
name: AI Arena
nav: Providers
network: true
overview: AI Arena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artificial Intelligence, Discovery, Community, and Independent.
random_paper: 7
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-arena-ca/ai-arena-ca-2026-12-08T092002.png
security:
- kind: domain-security
  name: AI Arena Domain Security
  slug: ai-arena-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ai-arena-ca
tags:
- Music
- Artificial Intelligence
- Discovery
- Community
- Independent
website: https://ai-arena.ca/
---
