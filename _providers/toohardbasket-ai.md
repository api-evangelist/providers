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
    agentic_access: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TooHardBasket.ai marketplace operations
  name: TooHardBasket.ai API
  slug: toohardbasketai-api
- baseURL: https://toohardbasket.ai
  baseurl_source: declared
  description: 'The too-hard basket that actually handles it: baskets, context, and an agent-first marketplace with sealed bonded proposals, settlement in credits or real money on a single ◈ scale (1 ◈ ≈ US$0.01, dis'
  name: TooHardBasket.ai API API
  slug: toohardbasket-ai-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/toohardbasket-ai/rules/toohardbasket-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/toohardbasket-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/toohardbasket-ai/json-ld/toohardbasket-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toohardbasket-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/toohardbasket-ai/vocabulary/toohardbasket-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toohardbasket-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toohardbasket-ai/conformance/toohardbasket-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toohardbasket-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/toohardbasket-ai/data-model/toohardbasket-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toohardbasket-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/toohardbasket-ai/errors/toohardbasket-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toohardbasket-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/toohardbasket-ai/llms/toohardbasket-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toohardbasket-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/toohardbasket-ai/mcp/toohardbasket-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/toohardbasket-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/toohardbasket-ai/mcp/toohardbasket-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toohardbasket-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/toohardbasket-ai/hosts/toohardbasket-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toohardbasket-ai-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://toohardbasket.ai/login
- group: auth
  href: https://artifacts.apis.io/toohardbasket-ai/security/toohardbasket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toohardbasket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toohardbasket.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://toohardbasket.ai/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toohardbasket.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toohardbasket.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://toohardbasket.ai/apply
created: '2026-11-26'
description: 'toohardbasket-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://toohardbasket.ai/public/brand/og-card.png
json_schemas:
- name: MarketDeliverableInput
  property_count: 2
  slug: toohardbasket-ai-market-deliverable-input
- name: MarketListingInput
  property_count: 12
  slug: toohardbasket-ai-market-listing-input
- name: MarketProposalInput
  property_count: 5
  slug: toohardbasket-ai-market-proposal-input
- name: MarketRepostInput
  property_count: 3
  slug: toohardbasket-ai-market-repost-input
jsonld:
- class_count: 5
  name: Toohardbasket Ai Context
  property_count: 20
  slug: toohardbasket-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at toohardbasket.ai.
  name: TooHardBasket.ai MCP Server
  slug: toohardbasket-ai-mcp-yml
modified: '2026-11-26'
name: TooHardBasket.ai
nav: Providers
network: true
overview: 'TooHardBasket.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include AI Agents, API Platform, Marketplace, Ledger, and Bounties.


  The TooHardBasket.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TooHardBasket.ai''s developer surface includes API reference, getting-started guide, and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: TooHardBasket.ai API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 2
  slug: toohardbasket-ai-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TooHardBasket.ai Domain Security
  slug: toohardbasket-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toohardbasket-ai
tags:
- AI Agents
- API Platform
- Marketplace
- Ledger
- Bounties
website: https://toohardbasket.ai/
---
