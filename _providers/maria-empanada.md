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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/maria-empanada/llms/maria-empanada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maria-empanada-llms.txt
- group: other
  href: https://artifacts.apis.io/maria-empanada/hosts/maria-empanada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maria-empanada-hosts.yml
- group: other
  href: https://artifacts.apis.io/maria-empanada/vendors/maria-empanada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maria-empanada-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maria-empanada/security/maria-empanada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maria-empanada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mariaempanada.com/
created: '2026-12-15'
description: Maria Empanada is an Argentinian restaurant located in Colorado, offering a wide variety of traditional empanadas with savory or sweet fillings. The business emphasizes handcrafted recipes, catering services, gift cards, and online ordering, aiming to bring the taste of Buenos Aires to its customers. It provides events, catering, and a story rooted in family heritage, reflecting authentic culinary traditions.
layout: provider
modified: '2026-12-15'
name: Maria Empanada
nav: Providers
network: true
overview: Maria Empanada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant and Catering.
random_paper: 30
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maria Empanada Domain Security
  slug: maria-empanada-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maria-empanada
tags:
- Restaurant
- Catering
website: https://www.mariaempanada.com/
---
