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
- description: Machine-readable API exposing tools list for SteamCozy via MCP JSON-RPC.
  name: SteamCozy MCP API
  slug: steamcozy-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/steamcozy-com/llms/steamcozy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steamcozy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/steamcozy-com/well-known/steamcozy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steamcozy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/steamcozy-com/hosts/steamcozy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steamcozy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/steamcozy-com/vendors/steamcozy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steamcozy-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steamcozy.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://steamcozy.com/news/index.html
- group: auth
  href: https://artifacts.apis.io/steamcozy-com/security/steamcozy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steamcozy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steamcozy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://steamcozy.com/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://steamcozy.com/api/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steamcozy.com/terms/
created: '2026-11-26'
description: SteamCozy is an independent, ad‑free reference site for Steam games, providing deep, sourced game wikis and data‑driven discovery. It aggregates review scores, achievement statistics, store records and official announcements from Steam’s public interfaces. Run from Australia by wuko, the platform emphasizes reproducible rankings and fully cited facts, built on a semantic graph of over 80,000 Steam titles. The service is free of advertisements and aims to serve gamers, researchers and developers needing reliable game metadata.
image: https://cdn.cloudflare.steamstatic.com/steam/apps/1245620/header.jpg
layout: provider
modified: '2026-11-26'
name: SteamCozy
nav: Providers
network: true
overview: 'SteamCozy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Data, Open Source, and Australia.


  SteamCozy''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SteamCozy Domain Security
  slug: steamcozy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: steamcozy-com
tags:
- Gaming
- Data
- Open Source
- Australia
website: https://steamcozy.com/
---
