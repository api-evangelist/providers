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
  href: https://artifacts.apis.io/tippingrules-com/hosts/tippingrules-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tippingrules-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tippingrules-com/vendors/tippingrules-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tippingrules-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tippingrules-com/security/tippingrules-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tippingrules-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tippingrules.com/
coverage:
  checked: '2026-11-26'
  detail: Tipping Rules operates as a progressive web app without a public API surface.
  evidence:
  - status: 200
    url: https://tippingrules.com/
  reason: tenant-only
  state: none
created: '2026-11-26'
description: Tipping Rules provides independent, curated tipping guidance for over 200 destinations worldwide. The site offers country-specific tipping norms, a calculator, an interactive world map, downloadable datasets, and detailed guides, all reviewed against current sources and updated regularly. It operates as a progressive web app without requiring accounts, aiming to help travelers understand local tipping customs and avoid over- or under-tipping.
image: https://www.tippingrules.com/og-default.png
layout: provider
modified: '2026-11-26'
name: Tipping Rules
nav: Providers
network: true
overview: Tipping Rules is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Tipping, and Travel Guides.
random_paper: 2
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.0
  provenance:
    mcp: derived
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
  name: Tipping Rules Domain Security
  slug: tippingrules-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tippingrules-com
tags:
- Travel
- Tipping
- Travel Guides
website: https://tippingrules.com/
---
