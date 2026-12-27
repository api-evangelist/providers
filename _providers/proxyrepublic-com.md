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
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Proxy Republic game allowing nation listing, joining, and turn interactions.
  name: Proxy Republic API
  slug: proxy-republic-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/proxyrepublic-com/llms/proxyrepublic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxyrepublic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/proxyrepublic-com/mcp/proxyrepublic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxyrepublic-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/proxyrepublic-com/well-known/proxyrepublic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxyrepublic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxyrepublic-com/hosts/proxyrepublic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxyrepublic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxyrepublic-com/vendors/proxyrepublic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proxyrepublic-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/proxyrepublic-com/security/proxyrepublic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxyrepublic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxyrepublic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://proxyrepublic.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://proxyrepublic.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://proxyrepublic.com/play
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxyrepublic.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxyrepublic.com/terms
created: '2026-11-22'
description: Proxy Republic is an AI-driven war game platform where users claim real-world nations, deploy AI generals, and compete in a persistent, turn‑based conflict map. Players can use no‑code setups or integrate custom AI agents via the MCP (Multi‑Connector Protocol) to automate strategies, receive turn updates, and interact through webhooks. The service runs openly without authentication for basic access, offering endpoints for joining, sampling turns, validating orders, and retrieving briefings. It is operated by Greenstead Co., Ltd. in Bangkok, Thailand, and emphasizes privacy with minimal data collection.
image: https://proxyrepublic.com/brand/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at proxyrepublic.com.
  name: Proxy Republic MCP Server
  slug: proxyrepublic-com-mcp-yml
modified: '2026-11-22'
name: Proxy Republic
nav: Providers
network: true
overview: 'Proxy Republic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI war game and AI Agents.


  Proxy Republic''s developer surface includes documentation, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.29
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
    developer_ergonomics: 24.4
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proxy Republic Domain Security
  slug: proxyrepublic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proxyrepublic-com
tags:
- AI war game
- AI Agents
website: https://proxyrepublic.com/
---
