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
- description: Remote MCP server (streamable HTTP) that lets coding agents read frozen requirements, report progress, and submit delivery evidence. Requires an Authorization bearer token from a BriefPort Agent Conne
  name: BriefPort Agent Delivery MCP Server
  slug: briefport-agent-delivery-mcp
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/briefport-io/hosts/briefport-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/briefport-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/briefport-io/security/briefport-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/briefport-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://briefport.io/
created: '2026-12-24'
description: BriefPort Agent Delivery (briefport.io) publishes a remote Model Context Protocol server, listed in the official MCP Registry as io.briefport/agent-delivery, through which coding agents read frozen requirements, report progress on the work, and submit delivery evidence. Agents connect over streamable HTTP with a bearer token issued from a BriefPort Agent Connection.
layout: provider
mcp_servers:
- description: Coding agents read frozen requirements, report progress, and submit delivery evidence.
  name: BriefPort Agent Delivery MCP Server
  slug: briefport-agent-delivery
modified: '2026-12-24'
name: BriefPort Agent Delivery
nav: Providers
network: true
overview: BriefPort Agent Delivery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Coding Agents, and Requirements.
random_paper: 34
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
  name: BriefPort Agent Delivery Domain Security
  slug: briefport-io-domain-security
  summary_line: DNSSEC · DMARC
slug: briefport-io
tags:
- Company
- MCP
- AI Agents
- Coding Agents
- Requirements
- Software Delivery
website: https://briefport.io/
---
