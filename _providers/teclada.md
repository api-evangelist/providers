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
  href: https://artifacts.apis.io/teclada/hosts/teclada-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teclada-hosts.yml
- group: other
  href: https://artifacts.apis.io/teclada/vendors/teclada-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teclada-vendors.yml
- group: build
  href: https://artifacts.apis.io/teclada/packages/teclada-packages.yml
  title: ''
  type: SDKs
  url: packages/teclada-packages.yml
- group: build
  href: https://artifacts.apis.io/teclada/packages/teclada-packages.yml
  title: ''
  type: Packages
  url: packages/teclada-packages.yml
- group: auth
  href: https://artifacts.apis.io/teclada/security/teclada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teclada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teclada.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Teclada
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Teclada/teclada/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Teclada/teclada/wiki/Installing-Teclada
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Teclada/teclada
coverage:
  checked: '2026-12-24'
  detail: Teclada's homepage www.teclada.com renders only the word "teclada", its GitHub wiki documents a browser terminal and host daemon with no API, and the app host app.teclada.com named in the docs did not connect; the last release (0.0.53) was 2023-06-06.
  evidence:
  - status: 200
    url: https://www.teclada.com/
  - status: 200
    url: https://github.com/Teclada/teclada/wiki
  - status: 0
    url: https://app.teclada.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Teclada is a Y Combinator Winter 2023 company based in San Francisco building browser-based remote shell access ("Think SSH, but from your browser"). Users install a host daemon that connects outward to the Teclada web app, then run commands from the browser with per-command pseudoterminals, real-time sharing and access control, and an ai: prefix that writes shell commands. It publishes user documentation on its GitHub wiki and binaries via GitHub releases and a Homebrew tap, but no public API.'
layout: provider
modified: '2026-12-24'
name: Teclada
nav: Providers
network: true
overview: 'Teclada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Terminal, Remote Access, and SSH.


  Teclada''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 44.6
    operational_transparency: 4.8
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
  name: Teclada Domain Security
  slug: teclada-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teclada
tags:
- Company
- Developer Tools
- Terminal
- Remote Access
- SSH
- Collaboration
website: https://www.teclada.com/
---
