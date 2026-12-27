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
    agentic_access: derived
    agentic_commerce: false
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
  score: 7.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: x402 Counterparty Score Agentic Access
  operation_count: 3
  slug: x402score-org-agentic-access
  summary_line: 3 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Decision-grade counterparty scores for the x402 ecosystem via MCP.
  name: x402 Counterparty Score API
  slug: x402-counterparty-score-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/x402score-org/agentic-access/x402score-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x402score-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/x402score-org/rules/x402score-org-rules.yml
  title: ''
  type: Spectral
  url: rules/x402score-org-rules.yml
- group: design
  href: https://artifacts.apis.io/x402score-org/errors/x402score-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x402score-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x402score-org/conformance/x402score-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x402score-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x402score-org/llms/x402score-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x402score-org-llms.txt
- group: build
  href: https://artifacts.apis.io/x402score-org/mcp/x402score-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/x402score-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/x402score-org/mcp/x402score-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/x402score-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/x402score-org/hosts/x402score-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x402score-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/x402score-org/vendors/x402score-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x402score-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/x402score-org/security/x402score-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x402score-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x402score.org/
- group: docs
  title: ''
  type: Documentation
  url: https://x402score.org/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://x402score.org/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://x402score.org/methodology
- group: agent
  title: ''
  type: llms
  url: https://x402score.org/llms.txt
created: '2026-11-28'
description: x402 Counterparty Score provides decision‑grade counterparty scores for the x402 ecosystem. The scores are sold to AI agents that access the service via the Model Context Protocol (MCP) and are paid per call in USDC on Base mainnet at $0.02 per call. Each response includes a trust verdict (trusted, caution, avoid) together with wash‑trading ratio, real‑buyer count and repeat‑buyer rate, and is refreshed within the past 24 hours.
layout: provider
mcp_servers:
- description: Remote MCP server at x402score.org.
  name: x402 Counterparty Score MCP Server
  slug: x402score-org-mcp-yml
modified: '2026-11-28'
name: x402 Counterparty Score
nav: Providers
network: true
overview: 'x402 Counterparty Score is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Counterparty Scoring, AI Agents, MCP, Onchain Payments, and USDC.


  The x402 Counterparty Score catalog on APIs.io includes 1 Spectral governance ruleset.


  x402 Counterparty Score''s developer surface includes documentation, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: x402 Counterparty Score API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: x402score-org-rules
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 19.5
      score: 4.2
      weight: 0.15
    base: 14.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: x402 Counterparty Score Domain Security
  slug: x402score-org-domain-security
  summary_line: TLSv1.3
slug: x402score-org
tags:
- Counterparty Scoring
- AI Agents
- MCP
- Onchain Payments
- USDC
- Base Mainnet
website: https://x402score.org/
---
