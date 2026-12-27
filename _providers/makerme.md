---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/makerme/security/makerme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makerme-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/makerme/mcp/makerme-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makerme-mcp.yml
- group: other
  href: https://artifacts.apis.io/makerme/a2a/makerme-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/makerme-a2a.yml
- group: company
  title: ''
  type: Website
  url: https://maker.co
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://maker.co/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Maker.me is a company surfaced as a portfolio company of 500-global and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
layout: provider
mcp_servers:
- description: Maker publishes an official hosted, remote MCP (Model Context Protocol) server that connects AI assistants directly to a user's Maker account. The assistant can do roughly anything a user can do in th
  name: Maker MCP Server
  slug: maker-mcp-server
modified: '2026-07-17'
name: Maker.me
nav: Providers
network: true
overview: Maker.me is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company and A2A.
random_paper: 18
scopes:
- name: Maker.me Scopes
  scope_count: 2
  slug: makerme-scopes
  summary_line: 2 scopes
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 38.3
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makerme/makerme-2026-07-25T225948.png
security:
- kind: authentication
  name: Maker.me Authentication
  slug: makerme-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Maker.me Domain Security
  slug: makerme-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: makerme
tags:
- Company
- A2A
website: https://maker.co
---
