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
  href: https://artifacts.apis.io/qquickpick-com/llms/qquickpick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qquickpick-com-llms.txt
- group: other
  href: https://artifacts.apis.io/qquickpick-com/hosts/qquickpick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qquickpick-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qquickpick-com/vendors/qquickpick-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qquickpick-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qquickpick-com/security/qquickpick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qquickpick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qquickpick.com/
coverage:
  checked: '2026-11-22'
  detail: No public developer documentation or API specifications were found on the website.
  evidence:
  - status: 200
    url: https://qquickpick.com/
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: QQuickpick is an online platform that helps users quickly discover and stream movies and TV shows across multiple services. By aggregating content from providers like Netflix, Disney+, Hulu, Prime Video, and others, it offers fast filtering and AI‑assisted recommendations. The service aims to reduce the time spent searching for entertainment, presenting curated lists and direct links to watch content instantly. QQuickpick positions itself as a fast, AI‑enhanced movie picker for impatient viewers.
layout: provider
modified: '2026-11-22'
name: QQuickpick
nav: Providers
network: true
overview: QQuickpick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Movies, TV Shows, Artificial Intelligence, and Entertainment.
random_paper: 1
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QQuickpick Domain Security
  slug: qquickpick-com-domain-security
  summary_line: no transport/DNS hardening detected
slug: qquickpick-com
tags:
- Streaming
- Movies
- TV Shows
- Artificial Intelligence
- Entertainment
website: https://qquickpick.com/
---
