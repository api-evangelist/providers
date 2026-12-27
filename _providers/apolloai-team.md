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
  href: https://artifacts.apis.io/apolloai-team/hosts/apolloai-team-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apolloai-team-hosts.yml
- group: build
  href: https://artifacts.apis.io/apolloai-team/packages/apolloai-team-packages.yml
  title: ''
  type: SDKs
  url: packages/apolloai-team-packages.yml
- group: build
  href: https://artifacts.apis.io/apolloai-team/packages/apolloai-team-packages.yml
  title: ''
  type: Packages
  url: packages/apolloai-team-packages.yml
- group: auth
  href: https://artifacts.apis.io/apolloai-team/security/apolloai-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apolloai-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apolloai.team/
coverage:
  checked: '2026-12-24'
  detail: apolloai.team no longer resolves in DNS (Cloudflare NS, no A record), so the registry-listed MCP endpoint https://apolloai.team/mcp is unreachable, and the publisher repository was repurposed for BNM Data Shop (bnm.farm) on 2026-08-26.
  evidence:
  - status: 0
    url: https://apolloai.team/
  - status: 0
    url: https://apolloai.team/mcp
  - status: 200
    url: https://raw.githubusercontent.com/bnmbnmai/mcp-proxy/main/server.json
  - status: 200
    url: https://registry.npmjs.org/@apollo_ai%2fmcp-proxy
  reason: defunct
  state: none
created: '2026-12-24'
description: 'Apollo Intelligence Network was a pay-per-call data service for AI agents at apolloai.team, published to the official MCP Registry as team.apolloai/intelligence and io.github.bnmbnmai/apollo-intelligence: OSINT, intelligence feeds, DeFi and crypto data, security scanning, weather, DNS and proxy tools sold through x402 micropayments in USDC, served from a remote MCP endpoint and an npm stdio package (@apollo_ai/mcp-proxy). The apolloai.team domain no longer resolves and the publisher''s repository was repurposed in August 2026 for BNM Data Shop (bnm.farm).'
layout: provider
modified: '2026-12-24'
name: Apollo Intelligence Network
nav: Providers
network: true
overview: Apollo Intelligence Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, x402, OSINT, and DeFi.
random_paper: 37
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Apollo Intelligence Network Domain Security
  slug: apolloai-team-domain-security
  summary_line: no transport/DNS hardening detected
slug: apolloai-team
tags:
- Company
- MCP
- x402
- OSINT
- DeFi
- Agents
- Retired
website: https://apolloai.team/
---
