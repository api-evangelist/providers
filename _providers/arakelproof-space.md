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
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server registered as space.arakelproof.edge/eventedge for prediction-market monitoring, AI-agent context and recurring x402 machine checks. Unreachable (HTTP 530, Cloudflare
  name: EventEdge Oracle MCP Server
  slug: eventedge-oracle-mcp
- description: Remote streamable-HTTP MCP server registered as space.arakelproof.proof/arakel offering OFAC wallet screening and FDA, USAspending and Federal Register lookups with signed machine evidence paid via x4
  name: ARAKEL Machine Evidence Network MCP Server
  slug: arakel-machine-evidence-mcp
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/arakelproof-space/hosts/arakelproof-space-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arakelproof-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/arakelproof-space/vendors/arakelproof-space-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arakelproof-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arakelproof-space/security/arakelproof-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arakelproof-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arakelproof.space/
coverage:
  checked: '2026-12-24'
  detail: The only published surface is two remote MCP servers in the official MCP Registry (last registered 2026-09-18), and on 2026-12-24 both edge.arakelproof.space/mcp and proof.arakelproof.space/mcp returned HTTP 530 Cloudflare error 1033 (tunnel not connected) while the apex arakelproof.space has Cloudflare nameservers but no A record, so no website, docs or tool list exists to read.
  evidence:
  - status: 0
    url: https://arakelproof.space/
  - status: 530
    url: https://edge.arakelproof.space/mcp
  - status: 530
    url: https://proof.arakelproof.space/mcp
  - status: 530
    url: https://edge.arakelproof.space/
  reason: defunct
  state: none
created: '2026-12-24'
description: EventEdge Oracle is a prediction-market intelligence service published to the official MCP Registry by the arakelproof.space namespace, described as prediction-market monitoring, AI-agent context, cross-market signals and recurring x402 machine checks, with no trade execution. The same namespace also registered ARAKEL Machine Evidence Network (OFAC wallet screening, FDA, USAspending and Federal Register lookups with signed machine evidence). As of 2026-12-24 both remote MCP endpoints return Cloudflare error 1033 and the apex domain does not resolve.
layout: provider
mcp_servers:
- description: Prediction-market monitoring, AI-agent context, and recurring x402 machine checks.
  name: EventEdge Oracle MCP Server
  slug: space-arakelproof-edge-eventedge
modified: '2026-12-24'
name: EventEdge Oracle
nav: Providers
network: true
overview: EventEdge Oracle is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Prediction Markets, x402, and Compliance.
random_paper: 23
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 6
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
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EventEdge Oracle Domain Security
  slug: arakelproof-space-domain-security
  summary_line: no transport/DNS hardening detected
slug: arakelproof-space
tags:
- Company
- MCP
- Prediction Markets
- x402
- Compliance
- Sanctions Screening
- AI Agents
website: https://arakelproof.space/
---
