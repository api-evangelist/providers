---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: NameIntel Agentic Access
  operation_count: 6
  slug: nameintel-io-agentic-access
  summary_line: 6 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.nameintel.io
  baseurl_source: declared
  description: The scoring API from NameIntel — 6 operation(s) for scoring.
  name: NameIntel Scoring API
  slug: nameintel-io-scoring-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/nameintel-io/agentic-access/nameintel-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nameintel-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nameintel-io/rules/nameintel-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nameintel-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nameintel-io/vocabulary/nameintel-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nameintel-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nameintel-io/errors/nameintel-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nameintel-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nameintel-io/conformance/nameintel-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nameintel-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nameintel-io/llms/nameintel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nameintel-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nameintel-io/mcp/nameintel-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nameintel-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nameintel-io/hosts/nameintel-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nameintel-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nameintel-io/vendors/nameintel-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nameintel-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nameintel-io/security/nameintel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nameintel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nameintel.io/
created: '2026-11-19'
description: NameIntel provides a remote MCP server and REST API that scores candidate brand names across five dimensions—domain availability, USPTO trademark conflict, social‑handle availability, SEO strength, and AI findability. It operates without API keys or accounts; payment via USDC on Base or Solana authenticates each call. The service targets AI agents and developers needing comprehensive name intelligence in a single request.
image: https://nameintel.io/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nameintel.io.
  name: NameIntel MCP Server
  slug: nameintel-io-mcp-yml
modified: '2026-11-19'
name: NameIntel
nav: Providers
network: true
overview: 'NameIntel publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Scoring API. Tagged areas include Company, Artificial Intelligence, Naming, MCP, and Branding.


  The NameIntel catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: NameIntel API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: nameintel-io-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NameIntel Domain Security
  slug: nameintel-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nameintel-io
tags:
- Company
- Artificial Intelligence
- Naming
- MCP
- Branding
website: https://nameintel.io/
---
