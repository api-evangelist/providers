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
  href: https://artifacts.apis.io/vincue/hosts/vincue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vincue-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://vincue.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vincue.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://vincue.com/resources/news/bob-ruth-ford/
- group: auth
  href: https://artifacts.apis.io/vincue/security/vincue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vincue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vincue.com/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI or other machine‑readable contract was found after probing common API hosts (e.g., https://api.vincue.com/openapi.json returned 404).
  evidence:
  - status: 404
    url: https://api.vincue.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: VinCue provides automotive inventory solutions that help dealers manage vehicle lifecycle, improve efficiency, profitability, and growth. Their platform offers coordinated inventory operations, market analytics, and intelligent buying tools, supporting dealers through resources, support, and a community of industry events and podcasts. VinCue aims to modernize automotive inventory management for the next generation.
image: https://vincue.com/wp-content/uploads/2024/01/vincue-website-Home-Page-Hero.jpg
layout: provider
modified: '2026-11-15'
name: VinCue
nav: Providers
network: true
overview: 'VinCue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Inventory, Dealership, Software-as-a-Service, and Platform.


  VinCue''s developer surface includes support and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VinCue Domain Security
  slug: vincue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vincue
tags:
- Automotive
- Inventory
- Dealership
- Software-as-a-Service
- Platform
website: https://vincue.com/
---
