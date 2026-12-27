---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Precision Algorithms Agentic Access
  operation_count: 13
  slug: precision-algorithms-data-api-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for researching Kalshi and Polymarket markets. The public tool list covers market search, price history, settlements, incentives, catalysts, trader leaderboards and r
  name: Precision Algorithms MCP Server
  slug: precision-algorithms-mcp-server
- baseURL: https://markets.precisionalgorithms.com
  baseurl_source: declared
  description: The Markets API from Precision Algorithms, for markets.
  name: Precision Algorithms Markets API
  slug: precision-algorithms-data-api-markets-api
- baseURL: https://markets.precisionalgorithms.com
  baseurl_source: declared
  description: The MCP API from Precision Algorithms, for mcp.
  name: Precision Algorithms MCP API
  slug: precision-algorithms-data-api-mcp-api
- baseURL: https://markets.precisionalgorithms.com
  baseurl_source: declared
  description: The Meta API from Precision Algorithms, for meta.
  name: Precision Algorithms Meta API
  slug: precision-algorithms-data-api-meta-api
- baseURL: https://markets.precisionalgorithms.com
  baseurl_source: declared
  description: The Performance API from Precision Algorithms, for performance.
  name: Precision Algorithms Performance API
  slug: precision-algorithms-data-api-performance-api
- baseURL: https://markets.precisionalgorithms.com
  baseurl_source: declared
  description: The Settled API from Precision Algorithms, for settled.
  name: Precision Algorithms Settled API
  slug: precision-algorithms-data-api-settled-api
- baseURL: https://markets.precisionalgorithms.com
  baseurl_source: declared
  description: The Twins API from Precision Algorithms, for twins.
  name: Precision Algorithms Twins API
  slug: precision-algorithms-data-api-twins-api
artifact_total: 27
common:
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/json-ld/precision-algorithms-data-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/precision-algorithms-data-api-context.jsonld
- group: agent
  href: https://artifacts.apis.io/precision-algorithms-data-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/conventions/precision-algorithms-data-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/precision-algorithms-data-api-conventions.yml
- group: auth
  href: https://artifacts.apis.io/precision-algorithms-data-api/security/precision-algorithms-data-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/precision-algorithms-data-api-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/lifecycle/precision-algorithms-data-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/precision-algorithms-data-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/errors/precision-algorithms-data-api-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/precision-algorithms-data-api-error-codes.yml
- group: other
  href: https://artifacts.apis.io/precision-algorithms-data-api/overlays/precision-algorithms-data-api-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/precision-algorithms-data-api-data-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/precision-algorithms-data-api/well-known/precision-algorithms-data-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/precision-algorithms-data-api-security.txt
- group: build
  href: https://artifacts.apis.io/precision-algorithms-data-api/integrations/precision-algorithms-data-api-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/precision-algorithms-data-api-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/precision-algorithms-data-api/security/precision-algorithms-data-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/precision-algorithms-data-api-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/precision-algorithms-data-api/agentic-access/precision-algorithms-data-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/precision-algorithms-data-api-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/precision-algorithms-data-api/rate-limits/precision-algorithms-data-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/precision-algorithms-data-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/rules/precision-algorithms-data-api-rules.yml
  title: ''
  type: Spectral
  url: rules/precision-algorithms-data-api-rules.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/vocabulary/precision-algorithms-data-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/precision-algorithms-data-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/data-model/precision-algorithms-data-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/precision-algorithms-data-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/errors/precision-algorithms-data-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/precision-algorithms-data-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/precision-algorithms-data-api/conformance/precision-algorithms-data-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precision-algorithms-data-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/precision-algorithms-data-api/well-known/precision-algorithms-data-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/precision-algorithms-data-api-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/precision-algorithms-data-api/plans/precision-algorithms-data-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precision-algorithms-data-api-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/precision-algorithms-data-api/authentication/precision-algorithms-data-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/precision-algorithms-data-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/precision-algorithms-data-api/llms/precision-algorithms-data-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precision-algorithms-data-api-llms.txt
- group: build
  href: https://artifacts.apis.io/precision-algorithms-data-api/mcp/precision-algorithms-data-api-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/precision-algorithms-data-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/precision-algorithms-data-api/mcp/precision-algorithms-data-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/precision-algorithms-data-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/precision-algorithms-data-api/hosts/precision-algorithms-data-api-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/precision-algorithms-data-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/precision-algorithms-data-api/vendors/precision-algorithms-data-api-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/precision-algorithms-data-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markets.precisionalgorithms.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markets.precisionalgorithms.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://markets.precisionalgorithms.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://markets.precisionalgorithms.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://markets.precisionalgorithms.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/precision-algorithms-data-api/security/precision-algorithms-data-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precision-algorithms-data-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markets.precisionalgorithms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://markets.precisionalgorithms.com/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://markets.precisionalgorithms.com/developers/api
- group: operate
  title: ''
  type: Support
  url: https://markets.precisionalgorithms.com/contact
- group: company
  title: ''
  type: Blog
  url: https://markets.precisionalgorithms.com/learn
- group: start
  title: ''
  type: DeveloperPortal
  url: https://markets.precisionalgorithms.com/developers
- group: start
  title: ''
  type: Login
  url: https://markets.precisionalgorithms.com/auth?mode=signin&next=%2F
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://markets.precisionalgorithms.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://markets.precisionalgorithms.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://markets.precisionalgorithms.com/auth?mode=signup&next=%2F
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/precisionalgorithms/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/precisionalgo
created: '2026-12-14'
description: Precision Algorithms publishes research on selected Kalshi and Polymarket prediction markets, comparing its own probability estimates with venue prices and labelling the source of each one. A read-only Data API and a remote MCP server give scripts and AI agents access to markets, price history, cross-venue pairs, venue incentives, trader leaderboards, settled results and graded performance. API keys come with the paid Precision+ and Quant Research Desk plans. It does not execute orders or hold funds. The markets site is run by Precision Algorithms, whose main site at precisionalgorithms.com also offers consulting.
image: https://markets.precisionalgorithms.com/og-image.jpg?v=6
json_schemas:
- name: BatchHistory
  property_count: 5
  slug: precision-algorithms-data-api-batch-history
- name: CatalystList
  property_count: 5
  slug: precision-algorithms-data-api-catalyst-list
- name: IncentiveList
  property_count: 5
  slug: precision-algorithms-data-api-incentive-list
- name: JsonRpcResponse
  property_count: 4
  slug: precision-algorithms-data-api-json-rpc-response
- name: MarketList
  property_count: 5
  slug: precision-algorithms-data-api-market-list
- name: Performance
  property_count: 4
  slug: precision-algorithms-data-api-performance
- name: TopTraderList
  property_count: 8
  slug: precision-algorithms-data-api-top-trader-list
- name: TwinList
  property_count: 5
  slug: precision-algorithms-data-api-twin-list
jsonld:
- class_count: 56
  name: Precision Algorithms Data Api Context
  property_count: 291
  slug: precision-algorithms-data-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at markets.precisionalgorithms.com over streamable HTTP requiring an API key; 12 tools listed.
  name: Precision Algorithms MCP Server
  slug: com-precisionalgorithms-markets
modified: '2026-12-24'
name: Precision Algorithms
nav: Providers
network: true
overview: 'Precision Algorithms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Markets API, MCP API, Meta API, and 4 more. Tagged areas include Company, Prediction-Market, Data API, AI Integration, and Analytics.


  The Precision Algorithms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Precision Algorithms'' developer surface includes authentication, pricing, getting-started guide, documentation, API reference, support, engineering blog, and 36 more developer resources.'
plans:
- name: Precision Algorithms Plans Pricing
  plan_count: 4
  slug: precision-algorithms-data-api-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Precision Algorithms Rate Limits
  slug: precision-algorithms-data-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Precision Algorithms API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 12
  slug: precision-algorithms-data-api-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.77
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 40.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Precision Algorithms Authentication
  slug: precision-algorithms-data-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Precision Algorithms Domain Security
  slug: precision-algorithms-data-api-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Precision Algorithms Vulnerability Disclosure
  slug: precision-algorithms-data-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: precision-algorithms-data-api-check-the-track-record
  slug: precision-algorithms-data-api-check-the-track-record
  url: https://artifacts.apis.io/precision-algorithms-data-api/skills/precision-algorithms-data-api-check-the-track-record.md
- name: precision-algorithms-data-api-compare-venues
  slug: precision-algorithms-data-api-compare-venues
  url: https://artifacts.apis.io/precision-algorithms-data-api/skills/precision-algorithms-data-api-compare-venues.md
- name: precision-algorithms-data-api-research-a-market
  slug: precision-algorithms-data-api-research-a-market
  url: https://artifacts.apis.io/precision-algorithms-data-api/skills/precision-algorithms-data-api-research-a-market.md
slug: precision-algorithms-data-api
tags:
- Company
- Prediction-Market
- Data API
- AI Integration
- Analytics
- Kalshi
- Polymarket
- MCP
website: https://markets.precisionalgorithms.com/
---
