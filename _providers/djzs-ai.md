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
    agent_card: flavored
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Deterministic pre‑execution audit services for autonomous trading agents.
  name: DJZS Protocol
  slug: djzs-protocol
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/djzs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/djzs-ai/conformance/djzs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/djzs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/djzs-ai/llms/djzs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/djzs-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/djzs-ai/a2a/djzs-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/djzs-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/djzs-ai/mcp/djzs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/djzs-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/djzs-ai/hosts/djzs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/djzs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/djzs-ai/vendors/djzs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/djzs-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/djzs-ai/security/djzs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/djzs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://djzs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://djzs.ai/guide
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.djzs.ai/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://djzs.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SIFR0-dev/djzs-AI
created: '2026-11-05'
description: DJZS AI, LLC provides deterministic pre‑execution audit services for autonomous trading agents. It reads the reasoning behind a trade and refuses it when the reason does not hold up, protecting bots from bad trades. The platform offers five free verdicts per day and charges 2.00 USDC per receipt on Base mainnet, with on‑chain proof of audit. It serves markets like Kalshi, Polymarket, Hyperliquid perps, and treasury bots, aiming to prevent erroneous orders before they fire.
image: https://djzs.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.djzs.ai.
  name: DJZS MCP Server
  slug: djzs-ai-mcp-yml
modified: '2026-11-05'
name: DJZS
nav: Providers
network: true
overview: 'DJZS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Auditing, Autonomous Agents, and Finance.


  DJZS''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 20.6
      score: 9.3
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 12.3
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DJZS Domain Security
  slug: djzs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: audit
  slug: djzs-ai-audit
  url: https://artifacts.apis.io/djzs-ai/skills/djzs-ai-audit.md
slug: djzs-ai
tags:
- Artificial Intelligence
- Trading
- Auditing
- Autonomous Agents
- Finance
website: https://djzs.ai/
---
