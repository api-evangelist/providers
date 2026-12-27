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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Horse Powertrain provides powertrain systems solutions.
  name: Horse Powertrain API
  slug: horse-powertrain-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/horse-powertrain/llms/horse-powertrain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horse-powertrain-llms.txt
- group: agent
  href: https://artifacts.apis.io/horse-powertrain/well-known/horse-powertrain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/horse-powertrain-well-known.yml
- group: other
  href: https://artifacts.apis.io/horse-powertrain/hosts/horse-powertrain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/horse-powertrain-hosts.yml
- group: other
  href: https://artifacts.apis.io/horse-powertrain/vendors/horse-powertrain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/horse-powertrain-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://horse-powertrain.com/privacy-policy?hsLang=en
- group: auth
  href: https://artifacts.apis.io/horse-powertrain/security/horse-powertrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horse-powertrain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://horse-powertrain.com
created: '2026-12-13'
description: Horse Powertrain provides next‑generation powertrain solutions, including combustion engines, hybrid systems, transmissions, and range extenders. With 19,000 experts across five R&D centers, the company drives innovation in mobility, sustainability, and performance for automotive manufacturers worldwide.
layout: provider
modified: '2026-12-13'
name: Horse Powertrain
nav: Providers
network: true
overview: Horse Powertrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Powertrain, Engineering, Hybrid, and Sustainability.
random_paper: 9
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Horse Powertrain Domain Security
  slug: horse-powertrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: horse-powertrain
tags:
- Automotive
- Powertrain
- Engineering
- Hybrid
- Sustainability
website: https://horse-powertrain.com
---
