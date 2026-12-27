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
  href: https://artifacts.apis.io/rutorrent/security/rutorrent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rutorrent-domain-security.yml
- group: other
  href: https://artifacts.apis.io/rutorrent/hosts/rutorrent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rutorrent-hosts.yml
- group: other
  href: https://artifacts.apis.io/rutorrent/vendors/rutorrent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rutorrent-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://publicsuffix.org/list/public_suffix_list.dat
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Novik/ruTorrent/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Novik/ruTorrent/wiki/WebSERVER
created: '2026-10-28'
description: ruTorrent is a web-based front‑end for the popular BitTorrent client rtorrent. It provides a lightweight, extensible interface that can be installed on low‑end servers or routers, offering features such as plugin support, customizable UI, and easy torrent management via a browser. The project is open‑source under GPL‑v3 and is maintained on GitHub, with documentation, releases, and community contributions available through its repository and wiki.
layout: provider
modified: '2026-10-28'
name: ruTorrent
nav: Providers
network: true
overview: 'ruTorrent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, BitTorrent, Open Source, Web UI, and GPLv3.


  ruTorrent''s developer surface includes documentation, getting-started guide, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rutorrent/rutorrent-2026-11-03T142600.png
security:
- kind: domain-security
  name: ruTorrent Domain Security
  slug: rutorrent-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rutorrent
tags:
- Company
- BitTorrent
- Open Source
- Web UI
- GPLv3
website: https://publicsuffix.org/list/public_suffix_list.dat
---
