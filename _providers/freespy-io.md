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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that brings FreeSpy's ad intelligence on Meta, TikTok and YouTube ads that are scaling into AI assistants, as published in the official MCP Regis
  name: FreeSpy MCP Server
  slug: freespy-mcp
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/freespy-io/hosts/freespy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/freespy-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/freespy-io/security/freespy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freespy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freespy.io/
created: '2026-12-25'
description: FreeSpy offers free ad intelligence for marketers, letting them see which Meta (Facebook and Instagram), TikTok and YouTube ads are scaling. It publishes a remote Model Context Protocol server, listed in the official MCP Registry as io.freespy/mcp, so the ad library can be queried from inside AI assistants such as Claude and ChatGPT over streamable HTTP at freespy.io/mcp.
layout: provider
mcp_servers:
- description: 'Free ad intelligence: see which Meta, TikTok and YouTube ads are scaling, right inside your AI.'
  name: FreeSpy MCP Server
  slug: io-freespy-mcp
modified: '2026-12-25'
name: FreeSpy
nav: Providers
network: true
overview: FreeSpy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Ad Intelligence, Marketing, and MCP.
random_paper: 27
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FreeSpy Domain Security
  slug: freespy-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freespy-io
tags:
- Company
- Advertising
- Ad Intelligence
- Marketing
- MCP
- Social Media
website: https://freespy.io/
---
