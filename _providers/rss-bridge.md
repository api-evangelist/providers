---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RSS-Bridge provides a web interface that generates RSS/Atom feeds for websites; it does not expose a public machine‑readable API.
  name: RSS-Bridge API
  slug: rss-bridge-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/rss-bridge/cli/rss-bridge-cli.yml
  title: ''
  type: CLI
  url: cli/rss-bridge-cli.yml
- group: auth
  href: https://artifacts.apis.io/rss-bridge/authentication/rss-bridge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rss-bridge-authentication.yml
- group: other
  href: https://artifacts.apis.io/rss-bridge/hosts/rss-bridge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rss-bridge-hosts.yml
- group: other
  href: https://artifacts.apis.io/rss-bridge/vendors/rss-bridge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rss-bridge-vendors.yml
- group: build
  href: https://artifacts.apis.io/rss-bridge/packages/rss-bridge-packages.yml
  title: ''
  type: SDKs
  url: packages/rss-bridge-packages.yml
- group: build
  href: https://artifacts.apis.io/rss-bridge/packages/rss-bridge-packages.yml
  title: ''
  type: Packages
  url: packages/rss-bridge-packages.yml
- group: auth
  href: https://artifacts.apis.io/rss-bridge/security/rss-bridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rss-bridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rss-bridge.org/
- group: docs
  title: ''
  type: Documentation
  url: https://rss-bridge.github.io/rss-bridge/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rss-bridge.github.io/rss-bridge/
- group: start
  title: ''
  type: GettingStarted
  url: https://rss-bridge.github.io/rss-bridge/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RSS-Bridge
coverage:
  checked: '2026-10-29'
  detail: The provider's documentation site https://rss-bridge.github.io/rss-bridge/ contains only HTML pages and no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://rss-bridge.github.io/rss-bridge/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: RSS-Bridge is an open-source PHP project that provides RSS/Atom feeds for websites that do not natively offer them. By running the bridge on a server, users can generate feeds for a wide variety of sites, including social media, video platforms, news sites, and many niche services. The project ships with hundreds of individual “bridges” that scrape content and expose it as standard RSS, enabling easy aggregation in any feed reader. RSS-Bridge can be self-hosted, customized, and extended, making it a flexible tool for developers and hobbyists who need universal access to web content through RSS.
image: https://rss-bridge.org/logo_600px.png
layout: provider
modified: '2026-10-28'
name: RSS-Bridge
nav: Providers
network: true
overview: 'RSS-Bridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, PHP, RSS, Aggregator, and Self-Hosted.


  RSS-Bridge''s developer surface includes CLI, authentication, documentation, getting-started guide, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 17.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rss-bridge/rss-bridge-2026-11-03T142500.png
security:
- kind: authentication
  name: RSS-Bridge Authentication
  slug: rss-bridge-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: RSS-Bridge Domain Security
  slug: rss-bridge-domain-security
  summary_line: TLSv1.3
slug: rss-bridge
tags:
- Open Source
- PHP
- RSS
- Aggregator
- Self-Hosted
website: https://rss-bridge.org/
---
