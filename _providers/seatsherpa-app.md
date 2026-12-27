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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Seat Sherpa provides a peer‑to‑peer carpooling service. The API documentation is hosted at the Seat Sherpa website, but no machine‑readable contract was found.
  name: Seat Sherpa API
  slug: seat-sherpa-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/seatsherpa-app/llms/seatsherpa-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seatsherpa-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/seatsherpa-app/mcp/seatsherpa-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seatsherpa-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/seatsherpa-app/hosts/seatsherpa-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seatsherpa-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/seatsherpa-app/vendors/seatsherpa-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seatsherpa-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://seatsherpa.app/guides/poparide-usa
- group: auth
  href: https://artifacts.apis.io/seatsherpa-app/security/seatsherpa-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seatsherpa-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seatsherpa.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seatsherpa.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seatsherpa.app/privacy
created: '2026-11-23'
description: Seat Sherpa, Inc. operates a peer-to-peer carpool coordination platform connecting drivers and passengers for long-distance trips across California and Nevada. The service helps users share travel costs, reduce emissions, and find convenient ride options via its web and mobile applications. It emphasizes safety with driver verification, insurance handling, and in‑app communication.
image: https://seatsherpa.app/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at seatsherpa.app.
  name: Seat Sherpa, Inc. MCP Server
  slug: seatsherpa-app-mcp-yml
modified: '2026-11-23'
name: Seat Sherpa, Inc.
nav: Providers
network: true
overview: 'Seat Sherpa, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Carpool, Transportation, Mobile App, Peer-to-Peer, and California.


  Seat Sherpa, Inc.''s developer surface includes documentation and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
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
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seat Sherpa, Inc. Domain Security
  slug: seatsherpa-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seatsherpa-app
tags:
- Carpool
- Transportation
- Mobile App
- Peer-to-Peer
- California
- Nevada
website: https://seatsherpa.app/
---
