---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: March Break Forensic Evidence Archive Agentic Access
  operation_count: 1
  slug: marchbreak-fun-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing a free evidence summary, a free evidence file listing and a metered x402 filtered evidence query over the March Break datasets.
  name: March Break Solana Forensic Evidence MCP
  slug: evidence-mcp
- description: A2A agent (JSON-RPC, protocol versions 1.0 and 0.3) answering questions over the March Break forensic archive with x402 v2 dataset queries.
  name: March Break Forensic Evidence Agent
  slug: evidence-a2a
- baseURL: https://marchbreak.fun
  baseurl_source: declared
  description: The X402 API from March Break Forensic Evidence Archive, for x402.
  name: March Break Forensic Evidence Archive X402 API
  slug: marchbreak-fun-x402-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/marchbreak-fun/agentic-access/marchbreak-fun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marchbreak-fun-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/marchbreak-fun/plans/marchbreak-fun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marchbreak-fun-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marchbreak-fun/rules/marchbreak-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/marchbreak-fun-rules.yml
- group: agent
  href: https://artifacts.apis.io/marchbreak-fun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marchbreak-fun/conventions/marchbreak-fun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marchbreak-fun-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marchbreak-fun/authentication/marchbreak-fun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marchbreak-fun-authentication.yml
- group: design
  href: https://artifacts.apis.io/marchbreak-fun/errors/marchbreak-fun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marchbreak-fun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marchbreak-fun/conformance/marchbreak-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marchbreak-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marchbreak-fun/llms/marchbreak-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marchbreak-fun-llms.txt
- group: other
  href: https://artifacts.apis.io/marchbreak-fun/a2a/marchbreak-fun-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/marchbreak-fun-a2a.yml
- group: build
  href: https://artifacts.apis.io/marchbreak-fun/mcp/marchbreak-fun-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/marchbreak-fun-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/marchbreak-fun/mcp/marchbreak-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marchbreak-fun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marchbreak-fun/well-known/marchbreak-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marchbreak-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/marchbreak-fun/hosts/marchbreak-fun-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marchbreak-fun-hosts.yml
- group: build
  href: https://artifacts.apis.io/marchbreak-fun/integrations/marchbreak-fun-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/marchbreak-fun-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marchbreak-fun/vendors/marchbreak-fun-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marchbreak-fun-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://marchbreak.fun/
- group: auth
  href: https://artifacts.apis.io/marchbreak-fun/security/marchbreak-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marchbreak-fun-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://marchbreak.fun/trace
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marchbreak.fun/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://marchbreak.fun/.well-known/x402.json
- group: other
  title: ''
  type: APICatalog
  url: https://marchbreak.fun/.well-known/api-catalog
created: '2026-12-23'
description: 'March Break (marchbreak.fun) is a forensic evidence archive published by Dunn Creative Services that documents Solana Pump.fun bonding-curve trading around the March 2024 Jito mempool feed shutdown, anchored to a Zenodo DOI. It serves free evidence downloads (CSV, JSON, Markdown, ZIP) plus agent-native access: a metered x402 v2 structured evidence query API paid in USDC, a remote Streamable HTTP MCP server, an A2A agent, an RFC 9727 API catalog, an agent skill and llms.txt.'
image: https://charm-quiet-river-solar.grok.me/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at marchbreak.fun over streamable HTTP; 3 tools listed.
  name: March Break Forensic Evidence Archive MCP Server
  slug: fun-marchbreak-evidence
modified: '2026-12-23'
name: March Break Forensic Evidence Archive
nav: Providers
network: true
overview: 'March Break Forensic Evidence Archive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including X402 API, and 2 more. Tagged areas include Company, Solana, Blockchain, Forensics, and Research Data.


  The March Break Forensic Evidence Archive catalog on APIs.io includes 1 Spectral governance ruleset.


  March Break Forensic Evidence Archive''s developer surface includes authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: March Break Forensic Evidence Archive Plans Pricing
  plan_count: 2
  slug: marchbreak-fun-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: March Break Forensic Evidence Archive Rate Limits
  slug: marchbreak-fun-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: March Break Forensic Evidence Archive API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: marchbreak-fun-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: March Break Forensic Evidence Archive Authentication
  slug: marchbreak-fun-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: March Break Forensic Evidence Archive Domain Security
  slug: marchbreak-fun-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: marchbreak-fun-query-evidence
  slug: marchbreak-fun-query-evidence
  url: https://artifacts.apis.io/marchbreak-fun/skills/marchbreak-fun-query-evidence.md
slug: marchbreak-fun
tags:
- Company
- Solana
- Blockchain
- Forensics
- Research Data
- x402
- MCP
- A2A
- Datasets
website: https://marchbreak.fun/
---
