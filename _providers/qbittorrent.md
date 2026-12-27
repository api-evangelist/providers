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
  href: https://artifacts.apis.io/qbittorrent/hosts/qbittorrent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qbittorrent-hosts.yml
- group: other
  href: https://artifacts.apis.io/qbittorrent/vendors/qbittorrent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qbittorrent-vendors.yml
- group: build
  href: https://artifacts.apis.io/qbittorrent/packages/qbittorrent-packages.yml
  title: ''
  type: SDKs
  url: packages/qbittorrent-packages.yml
- group: build
  href: https://artifacts.apis.io/qbittorrent/packages/qbittorrent-packages.yml
  title: ''
  type: Packages
  url: packages/qbittorrent-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.qbittorrent.org/team
- group: auth
  href: https://artifacts.apis.io/qbittorrent/security/qbittorrent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qbittorrent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qbittorrent.org/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/qbittorrent/qBittorrent
- group: operate
  title: ''
  type: Support
  url: https://forum.qbittorrent.org/
- group: company
  title: ''
  type: Blog
  url: https://www.qbittorrent.org/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.qbittorrent.org/download
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qbittorrent
created: '2026-10-28'
description: qBittorrent is an open‑source BitTorrent client written in C++/Qt that provides a feature‑rich, ad‑free, cross‑platform alternative to proprietary torrent clients. It supports full‑featured torrent management, integrated search, RSS feeds, encryption, DHT, PEX, and a web UI for remote control. The project is maintained by volunteers and released under the GPL‑3.0 license. It runs on Windows, macOS, Linux, FreeBSD and OS/2, and offers a clean UI resembling µTorrent while adding extensive configuration options and plugin support.
image: https://www.qbittorrent.org/favicon.ico
layout: provider
modified: '2026-10-28'
name: qBittorrent
nav: Providers
network: true
overview: 'qBittorrent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Torrent, Clients, Open Source, Cross-Platform, and Qt.


  qBittorrent''s developer surface includes documentation, support, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/qbittorrent/qbittorrent-2026-11-03T141743.png
security:
- kind: domain-security
  name: qBittorrent Domain Security
  slug: qbittorrent-domain-security
  summary_line: TLSv1.3 · HSTS
slug: qbittorrent
tags:
- Torrent
- Clients
- Open Source
- Cross-Platform
- Qt
website: https://qbittorrent.org/
---
