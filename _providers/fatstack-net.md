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
- description: API for managing payments on Fatstack platform.
  name: Payments API
  slug: payments-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.fatstack.net/docs/payments
- group: agent
  href: https://artifacts.apis.io/fatstack-net/mcp/fatstack-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fatstack-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/fatstack-net/hosts/fatstack-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fatstack-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/fatstack-net/vendors/fatstack-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fatstack-net-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.fatstack.net/console
- group: auth
  href: https://artifacts.apis.io/fatstack-net/security/fatstack-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fatstack-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fatstack.net/
- group: docs
  title: ''
  type: APIReference
  url: https://www.fatstack.net/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fatstack.net/docs/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fatstack.net/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fatstack.net/legal/privacy
created: '2026-11-07'
description: Fatstack provides a marketplace of pay‑per‑call tools for AI agents, offering API and MCP tools that charge per request in USDC on the Base blockchain. Agents can discover tools, pay per call without accounts or API keys, and receive results directly. The platform emphasizes on‑chain payments, no custodial holdings, and transparent pricing, with a catalog of utilities like HTML‑to‑JSON, CSV‑to‑JSON, and cron expression explanations. It aims to simplify integration for AI agents while ensuring secure, decentralized transactions.
image: https://www.fatstack.net/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.fatstack.net.
  name: Fatstack MCP Server
  slug: fatstack-net-mcp-yml
modified: '2026-11-07'
name: Fatstack
nav: Providers
network: true
overview: 'Fatstack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Pay-per-call, Blockchain, and Tools.


  Fatstack''s developer surface includes documentation, sandbox, API reference, getting-started guide, and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fatstack Domain Security
  slug: fatstack-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fatstack-net
tags:
- Artificial Intelligence
- Marketplace
- Pay-per-call
- Blockchain
- Tools
website: https://fatstack.net/
---
