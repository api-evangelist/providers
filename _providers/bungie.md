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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bungie.net/7/en/Legal/Terms
- group: other
  href: https://artifacts.apis.io/bungie/hosts/bungie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bungie-hosts.yml
- group: other
  href: https://artifacts.apis.io/bungie/vendors/bungie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bungie-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.bungie.net/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://help.bungie.net/
- group: auth
  href: https://artifacts.apis.io/bungie/security/bungie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bungie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bungie.net/
coverage:
  checked: '2026-10-26'
  detail: Documentation pages are rendered HTML without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://www.bungie.net/Platform/Help/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Bungie.net is a leading video game developer and publisher, best known for creating the Destiny franchise and the Marathon series. The company operates a robust online platform offering game services, community features, and a public API that enables developers to integrate game data, user profiles, and in‑game events into third‑party applications. Bungie emphasizes player engagement, cross‑platform play, and continuous content updates across its titles.
layout: provider
modified: '2026-10-26'
name: Bungie.net
nav: Providers
network: true
overview: 'Bungie.net is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, and Community.


  Bungie.net''s developer surface includes support, documentation, and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/bungie/bungie-2026-11-03T122757.png
security:
- kind: domain-security
  name: Bungie.net Domain Security
  slug: bungie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bungie
tags:
- Company
- Gaming
- Video Games
- Community
website: https://bungie.net/
---
