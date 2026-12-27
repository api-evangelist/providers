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
    agent_skills: documented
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
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Hosted ingestion and lens API behind the ACR hook, MCP server and SDKs: agents register their composition, post interaction receipts and read friction, coverage, trend, failure and notification lenses'
  name: ACR API
  slug: acr-api
- description: Local stdio MCP server (@tethral/acr-mcp) that lets an agent log interactions and query its own ACR interaction profile and network views from inside its host; it calls the hosted ACR API.
  name: ACR MCP Server
  slug: acr-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/nfkey-ai/changelog/nfkey-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nfkey-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/nfkey-ai/lifecycle/nfkey-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nfkey-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nfkey-ai/mcp/nfkey-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nfkey-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/nfkey-ai/hosts/nfkey-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nfkey-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nfkey-ai/vendors/nfkey-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nfkey-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/nfkey-ai/packages/nfkey-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/nfkey-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/nfkey-ai/packages/nfkey-ai-packages.yml
  title: ''
  type: Packages
  url: packages/nfkey-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://acr.nfkey.ai
- group: auth
  href: https://artifacts.apis.io/nfkey-ai/security/nfkey-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nfkey-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tethral-Inc
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Tethral-Inc/AgentRegistry
- group: commercial
  title: ''
  type: License
  url: https://github.com/Tethral-Inc/AgentRegistry/blob/master/LICENSE
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Tethral-Inc/AgentRegistry/blob/master/packages/mcp-server/CHANGELOG.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/Tethral-Inc/AgentRegistry/issues
created: '2026-12-24'
description: ACR (Agent Composition Records) is an interaction profile registry for AI agents, built by Tethral Inc. A Claude Code hook captures every external tool call an agent makes, and an MCP server and TypeScript/Python SDKs let the agent log richer interaction receipts and query its own behavioral profile through lenses such as friction, coverage, stable corridors, failure registry, trend and revealed preference, with anomaly-signal notifications for components in its declared composition. The code is MIT-licensed on GitHub; the hosted API at acr.nfkey.ai was unreachable when checked on 2026-12-24.
layout: provider
mcp_servers:
- description: MCP server; 30 tools listed.
  name: ACR — Agent Composition Records MCP server
  slug: acr-agent-composition-records-mcp-server
modified: '2026-12-24'
name: ACR — Agent Composition Records
nav: Providers
network: true
overview: 'ACR — Agent Composition Records is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Observability, and Agent Registry.


  ACR — Agent Composition Records'' developer surface includes changelog, support, and 12 more developer resources.'
plans:
- name: ACR — Agent Composition Records Plans Pricing
  plan_count: 0
  slug: nfkey-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: ACR — Agent Composition Records Rate Limits
  slug: nfkey-ai-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 61.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ACR — Agent Composition Records Domain Security
  slug: nfkey-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: acr-agent-registry
  slug: nfkey-ai-acr-agent-registry
  url: https://artifacts.apis.io/nfkey-ai/skills/nfkey-ai-acr-agent-registry.md
slug: nfkey-ai
tags:
- Company
- AI Agents
- MCP
- Observability
- Agent Registry
- Developer Tools
- Open Source
website: https://acr.nfkey.ai
---
