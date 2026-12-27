---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 2
  name: AgentToll Agentic Access
  operation_count: 121
  slug: agenttoll-dev-agentic-access
  summary_line: 121 operations · 91 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  description: The Admin API from AgentToll — 3 operation(s) for admin.
  name: AgentToll Admin API
  slug: agenttoll-dev-admin-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  description: The Agenttoll Receipt V1.md API from AgentToll — 1 operation(s) for agenttoll receipt v1.md.
  name: AgentToll Agenttoll Receipt V1.md API
  slug: agenttoll-dev-agenttoll-receipt-v1-md-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Info API from AgentToll — 1 operation(s) for info.
  name: AgentToll Info API
  slug: agenttoll-dev-info-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  description: The Llms Full.txt API from AgentToll — 1 operation(s) for llms full.txt.
  name: AgentToll Llms Full.txt API
  slug: agenttoll-dev-llms-full-txt-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  description: The Mcp API from AgentToll — 1 operation(s) for mcp.
  name: AgentToll MCP API
  slug: agenttoll-dev-mcp-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from AgentToll — 1 operation(s) for openapi.json.
  name: AgentToll Openapi.json API
  slug: agenttoll-dev-openapi-json-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  description: The Paid API from AgentToll — 107 operation(s) for paid.
  name: AgentToll Paid API
  slug: agenttoll-dev-paid-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Quote API from AgentToll — 1 operation(s) for quote.
  name: AgentToll Quote API
  slug: agenttoll-dev-quote-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  description: The Receipt API from AgentToll — 1 operation(s) for receipt.
  name: AgentToll Receipt API
  slug: agenttoll-dev-receipt-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Routes API from AgentToll — 1 operation(s) for routes.
  name: AgentToll Routes API
  slug: agenttoll-dev-routes-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The System API from AgentToll — 1 operation(s) for system.
  name: AgentToll System API
  slug: agenttoll-dev-system-api
- baseURL: https://agenttoll.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The .well Known API from AgentToll — 2 operation(s) for .well known.
  name: AgentToll .well Known API
  slug: agenttoll-dev-well-known-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/agenttoll-dev/capabilities/agenttoll-dev-capability-edges.yml
  title: AgentToll Business Capability Map
  type: CapabilityMap
  url: capabilities/agenttoll-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agenttoll-dev/agentic-access/agenttoll-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agenttoll-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agenttoll-dev/rules/agenttoll-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agenttoll-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agenttoll-dev/errors/agenttoll-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenttoll-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agenttoll-dev/conformance/agenttoll-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenttoll-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agenttoll-dev/llms/agenttoll-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenttoll-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/agenttoll-dev/mcp/agenttoll-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agenttoll-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agenttoll-dev/well-known/agenttoll-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agenttoll-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agenttoll-dev/hosts/agenttoll-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agenttoll-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agenttoll-dev/vendors/agenttoll-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agenttoll-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agenttoll-dev/security/agenttoll-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenttoll-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenttoll.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://agenttoll.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://agenttoll.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://agenttoll.dev/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huwhitememes
created: '2026-11-01'
description: AgentToll provides a marketplace of 115 priced AI work products across markets, contracts, OSINT, research, security, and public-data monitoring. Users can inspect task details, spend caps, seller info, expected results, and receipt paths before paying USDC on Base. The platform offers diverse data feeds including market trends, geopolitical signals, financial indicators, and more.
image: https://agenttoll.dev/og-card-v4.png
layout: provider
mcp_servers:
- description: Remote MCP server at agenttoll.dev.
  name: AgentToll MCP Server
  slug: agenttoll-dev-mcp-yml
modified: '2026-11-01'
name: AgentToll
nav: Providers
network: true
overview: 'AgentToll publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Admin API, Agenttoll Receipt V1.md API, Info API, and 9 more. Tagged areas include Artificial Intelligence, Marketplace, Payments, USDC, and Data Feed.


  The AgentToll catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentToll''s developer surface includes documentation, engineering blog, API reference, and 13 more developer resources.'
plans:
- name: AgentToll Plans Pricing
  plan_count: 1
  slug: agenttoll-dev-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: AgentToll API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: agenttoll-dev-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 19.5
      score: 4.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 45.9
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AgentToll Authentication
  slug: agenttoll-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AgentToll Domain Security
  slug: agenttoll-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agenttoll-dev
tags:
- Artificial Intelligence
- Marketplace
- Payments
- USDC
- Data Feed
- Agents
website: https://agenttoll.dev/
---
