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
api_count: 1
apis:
- description: API documented at https://docs.swarm0x.sh/api/
  name: Swarm0x API
  slug: swarm0x-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/swarm0x-sh/llms/swarm0x-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swarm0x-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/swarm0x-sh/hosts/swarm0x-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swarm0x-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/swarm0x-sh/vendors/swarm0x-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swarm0x-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/swarm0x-sh/packages/swarm0x-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/swarm0x-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/swarm0x-sh/packages/swarm0x-sh-packages.yml
  title: ''
  type: Packages
  url: packages/swarm0x-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/swarm0x-sh/security/swarm0x-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swarm0x-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swarm0x.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swarm0x.sh/
- group: other
  title: ''
  type: Explorer
  url: https://explorer.swarm0x.sh/
- group: other
  title: ''
  type: App
  url: https://app.swarm0x.sh/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swarm0xsh
- group: other
  title: ''
  type: Social
  url: https://x.com/swarm0xsh
- group: other
  title: ''
  type: Social
  url: https://t.me/swarm0xbot
coverage:
  checked: '2026-11-25'
  detail: OpenAPI spec at https://api.swarm0x.sh/v1/openapi.json returns HTTP 502, no machine‑readable contract found.
  evidence:
  - status: 502
    url: https://api.swarm0x.sh/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Swarm0x provides a command‑line and web console for interacting with the Robinhood Chain, a blockchain network. It lets users simulate token purchases, monitor wallet activity, set alerts, and receive notifications via Telegram, Discord or webhooks. The platform offers tools to check token taxes, price impact, and round‑trip costs, aiming to give transparent insight into on‑chain transactions without requiring private keys. Swarm0x also supplies an MCP endpoint for programmatic access.
image: https://swarm0x.sh/og.png
layout: provider
modified: '2026-11-25'
name: Swarm0x
nav: Providers
network: true
overview: 'Swarm0x is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, CLI, Monitoring, Alerts, and Open Source.


  Swarm0x''s developer surface includes documentation and 12 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swarm0x Domain Security
  slug: swarm0x-sh-domain-security
  summary_line: TLSv1.3
slug: swarm0x-sh
tags:
- Blockchain
- CLI
- Monitoring
- Alerts
- Open Source
website: https://swarm0x.sh/
---
