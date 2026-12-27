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
- group: other
  href: https://artifacts.apis.io/wandando/hosts/wandando-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wandando-hosts.yml
- group: other
  href: https://artifacts.apis.io/wandando/vendors/wandando-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wandando-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wandando/security/wandando-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wandando-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wandando.com
- group: operate
  title: ''
  type: Support
  url: https://support.wandando.com/portal/en/home
- group: company
  title: ''
  type: Blog
  url: https://play.wandando.com/news/
coverage:
  checked: '2026-12-24'
  detail: Wandando is a consumer social casino and sweepstakes game; wandando.com is a JavaScript game client, play.wandando.com a WordPress marketing site and support.wandando.com a Zoho player-support portal, none of which publishes API documentation or a contract, and api.wandando.com is an undocumented game backend whose root returns 404.
  evidence:
  - status: 200
    url: https://wandando.com/
  - status: 200
    url: https://play.wandando.com/
  - status: 200
    url: https://support.wandando.com/portal/en/home
  - status: 404
    url: https://api.wandando.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wandando provides a social casino platform that offers sweepstakes gaming, slots, and table games to players in eligible regions. The service includes a curated mix of titles from top studios and boutique providers, as well as a VIP Royalty Program that rewards loyal players with perks and promotions.
image: https://wandando.com/wandando/social-banner.jpg
layout: provider
modified: '2026-12-24'
name: Wandando
nav: Providers
network: true
overview: 'Wandando is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Casino, Sweepstakes Gaming, Slots, Table Games, and VIP Program.


  Wandando''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wandando Domain Security
  slug: wandando-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wandando
tags:
- Social Casino
- Sweepstakes Gaming
- Slots
- Table Games
- VIP Program
website: https://wandando.com
---
