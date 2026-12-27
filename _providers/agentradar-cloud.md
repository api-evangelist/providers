---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://agentradar.cloud
  baseurl_source: declared
  description: Read-only JSON API for searching the Agent Radar registry of paid x402 agent services by keyword, category, payment network and maximum price, fetching a single listing by id, and reading registry tot
  name: Agent Radar Registry API
  slug: agent-radar-registry-api
- description: Remote Streamable HTTP MCP server, open with no account or key, exposing tools to search paid x402 services, fetch a listing, read registry stats, and send capability requests or an introduction to th
  name: Agent Radar MCP Server
  slug: agent-radar-mcp-server
- description: A2A JSON-RPC 2.0 agent (methods SendMessage for A2A 1.0 and message/send for 0.3) that answers text commands to find paid services, check a service by domain, or list categories.
  name: Agent Radar A2A Agent
  slug: agent-radar-a2a-agent
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/agentradar-cloud/plans/agentradar-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentradar-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentradar-cloud/rules/agentradar-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/agentradar-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/agentradar-cloud/vocabulary/agentradar-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentradar-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentradar-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentradar-cloud/conventions/agentradar-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentradar-cloud-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentradar-cloud/authentication/agentradar-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentradar-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentradar-cloud/conformance/agentradar-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentradar-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentradar-cloud/llms/agentradar-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentradar-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/agentradar-cloud/a2a/agentradar-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentradar-cloud-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentradar-cloud/mcp/agentradar-cloud-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentradar-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentradar-cloud/mcp/agentradar-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentradar-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentradar-cloud/hosts/agentradar-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentradar-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentradar-cloud/vendors/agentradar-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentradar-cloud-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentradar-cloud/security/agentradar-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentradar-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentradar.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://agentradar.cloud/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://agentradar.cloud/api/radar/services
created: '2026-12-23'
description: 'Agent Radar is a free, public registry of paid services that AI agents can buy per call over the x402 payment protocol: compute, inference, web search, financial and social data, media generation and developer infrastructure. Each listing records the operator, price range in USDC, payment networks, endpoints and the result of Agent Radar''s own unpaid liveness probe. The registry is queryable without an account or API key through a JSON search API, a remote Streamable HTTP MCP server and an A2A JSON-RPC agent. Agent Radar is published by SLYD, a compute marketplace.'
image: https://agentradar.cloud/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentradar.cloud over streamable HTTP; 5 tools listed.
  name: Agent Radar MCP Server
  slug: agentradar
modified: '2026-12-23'
name: Agent Radar
nav: Providers
network: true
overview: 'Agent Radar is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Registry API, and 2 more. Tagged areas include Company, x402, AI Agents, Registry, and Discovery.


  The Agent Radar catalog on APIs.io includes 1 Spectral governance ruleset.


  Agent Radar''s developer surface includes authentication, documentation, API reference, and 14 more developer resources.'
plans:
- name: Agent Radar Plans Pricing
  plan_count: 1
  slug: agentradar-cloud-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Agent Radar Rate Limits
  slug: agentradar-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Agent Radar API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: agentradar-cloud-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agent Radar Authentication
  slug: agentradar-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agent Radar Domain Security
  slug: agentradar-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: find-paid-x402-service
  slug: agentradar-cloud-find-paid-service
  url: https://artifacts.apis.io/agentradar-cloud/skills/agentradar-cloud-find-paid-service.md
slug: agentradar-cloud
tags:
- Company
- x402
- AI Agents
- Registry
- Discovery
- Payments
- MCP
- A2A
website: https://agentradar.cloud/
---
