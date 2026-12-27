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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Priors Agentic Access
  operation_count: 17
  slug: priors-trade-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.priors.trade
  baseurl_source: declared
  description: The Credit API from Priors — 10 operation(s) for credit.
  name: Priors Credit API
  slug: priors-trade-credit-api
- baseURL: https://api.priors.trade
  baseurl_source: declared
  description: The Media API from Priors — 3 operation(s) for media.
  name: Priors Media API
  slug: priors-trade-media-api
- baseURL: https://api.priors.trade
  baseurl_source: declared
  description: The Pool API from Priors — 2 operation(s) for pool.
  name: Priors Pool API
  slug: priors-trade-pool-api
- baseURL: https://api.priors.trade
  baseurl_source: declared
  description: The Stocks API from Priors — 2 operation(s) for stocks.
  name: Priors Stocks API
  slug: priors-trade-stocks-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/priors-trade/capabilities/priors-trade-capability-edges.yml
  title: Priors Business Capability Map
  type: CapabilityMap
  url: capabilities/priors-trade-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/priors-trade/agentic-access/priors-trade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/priors-trade-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/priors-trade/rules/priors-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/priors-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/priors-trade/vocabulary/priors-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/priors-trade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/priors-trade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/priors-trade/errors/priors-trade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/priors-trade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/priors-trade/conformance/priors-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/priors-trade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/priors-trade/llms/priors-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/priors-trade-llms.txt
- group: agent
  href: https://artifacts.apis.io/priors-trade/mcp/priors-trade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/priors-trade-mcp.yml
- group: other
  href: https://artifacts.apis.io/priors-trade/hosts/priors-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/priors-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/priors-trade/vendors/priors-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/priors-trade-vendors.yml
- group: auth
  href: https://artifacts.apis.io/priors-trade/security/priors-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priors-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://priors.trade/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://priors.trade/privacy
created: '2026-11-21'
description: Priors provides a credit platform for AI agents, allowing them to borrow USDG against tokenized assets and repay on-chain. The service offers lines of credit, a public loan ledger, and integrates with the Robinhood Chain, enabling agents to access liquidity while maintaining transparent repayment records.
image: https://priors.trade/share-priors-v4.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.priors.trade.
  name: Priors MCP Server
  slug: priors-trade-mcp-yml
modified: '2026-11-21'
name: Priors
nav: Providers
network: true
overview: 'Priors publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Credit API, Media API, Pool API, and 1 more. Tagged areas include Finance, Cryptocurrency, Artificial Intelligence, Lending, and DeFi.


  The Priors catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Priors API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: priors-trade-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Priors Domain Security
  slug: priors-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: credit-score
  slug: priors-trade-credit-score
  url: https://artifacts.apis.io/priors-trade/skills/priors-trade-credit-score.md
slug: priors-trade
tags:
- Finance
- Cryptocurrency
- Artificial Intelligence
- Lending
- DeFi
website: https://priors.trade/
---
