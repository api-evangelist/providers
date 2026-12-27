---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OptionsAhoy Agentic Access
  operation_count: 11
  slug: optionsahoy-com-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://optionsahoy.com/mcp (Streamable HTTP, protocol version 2024-11-05, serverInfo OptionsAhoy 1.10.2, no authentication). initialize, tools/list, resources/
  name: OptionsAhoy MCP Server
  slug: optionsahoy-mcp-server
- description: 'Agent2Agent (A2A) protocol surface: an agent card served from https://optionsahoy.com/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC transport, version 1.10.2, provider AlphaLatitude Inc.'
  name: OptionsAhoy Equity Planner (A2A Agent)
  slug: optionsahoy-a2a-agent
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Single-stock concentration risk
  name: OptionsAhoy Concentration API
  phrasing_intents:
  - id: calculateConcentration
    intent: Quantify single-stock concentration risk
    question: How much drawdown would my concentrated stock take in a 30/50/70% market drop?
  phrasing_ops: 1
  slug: optionsahoy-com-concentration-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  conformant_ops: 3
  description: API inventory
  name: OptionsAhoy Discovery API
  phrasing_intents:
  - id: discover
    intent: Discover the API
    question: What endpoints does the OptionsAhoy API expose?
  - id: stats
    intent: Summarize MCP usage
    question: How many tool calls has MCP made in the last 24 hours?
  - id: badge
    intent: Get an MCP usage badge
    question: Can I show MCP usage as a shields.io badge?
  phrasing_ops: 3
  slug: optionsahoy-com-discovery-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Goal-funded equity-to-cash liquidation planning
  name: OptionsAhoy Equity Funding API
  phrasing_intents:
  - id: planEquityFunding
    intent: Compare equity-funding plans
    question: Which equity-funding plan maximizes my wealth at target?
  phrasing_ops: 1
  slug: optionsahoy-com-equityfunding-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Protective put, collar, and put spread pricing
  name: OptionsAhoy Hedging API
  phrasing_intents:
  - id: priceProtectivePut
    intent: Price a protective put or collar
    question: How much would a protective put cost on my stock position?
  phrasing_ops: 1
  slug: optionsahoy-com-hedging-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Incentive stock options
  name: OptionsAhoy ISO API
  phrasing_intents:
  - id: optimizeAmtIso
    intent: Optimize an ISO exercise schedule
    question: How do I maximize my after-tax value from exercising Incentive Stock Options?
  phrasing_ops: 1
  slug: optionsahoy-com-iso-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Non-qualified stock options
  name: OptionsAhoy NSO API
  phrasing_intents:
  - id: calculateNso
    intent: Compare selling vs holding after an NSO exercise
    question: What would my after-tax payout be if I exercised NSO shares at strike and sold immediately?
  phrasing_ops: 1
  slug: optionsahoy-com-nso-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Section 1202 qualification
  name: OptionsAhoy QSBS API
  phrasing_intents:
  - id: checkQsbs
    intent: Check QSBS qualification under Section 1202
    question: Can I qualify for Section 1202 QSBS exclusion on a sale?
  phrasing_ops: 1
  slug: optionsahoy-com-qsbs-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: Restricted stock units
  name: OptionsAhoy RSU API
  phrasing_intents:
  - id: calculateRsu
    intent: Sell RSUs at vest or hold for LTCG?
    question: Should I sell my RSUs at vest or hold for long-term capital gains?
  phrasing_ops: 1
  slug: optionsahoy-com-rsu-api
- baseURL: https://optionsahoy.com/api/v1
  baseurl_source: declared
  description: The RsuLotOptimize API from OptionsAhoy — 1 operation(s) for rsulotoptimize.
  name: OptionsAhoy Rsu Lot Optimize API
  phrasing_intents:
  - id: optimizeRsuLotOrder
    intent: Optimize the order to sell RSU lots
    question: Which RSU lots should I sell to minimize my tax bill?
  phrasing_ops: 1
  slug: optionsahoy-com-rsulotoptimize-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/optionsahoy-com/capabilities/optionsahoy-com-capability-edges.yml
  title: OptionsAhoy Business Capability Map
  type: CapabilityMap
  url: capabilities/optionsahoy-com-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://optionsahoy.com/for-agents
- group: agent
  href: https://artifacts.apis.io/optionsahoy-com/agentic-access/optionsahoy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optionsahoy-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/optionsahoy-com/security/optionsahoy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optionsahoy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optionsahoy-com/security/optionsahoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optionsahoy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optionsahoy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://optionsahoy.com/for-agents
- group: docs
  title: ''
  type: Documentation
  url: https://optionsahoy.com/for-agents
- group: docs
  title: ''
  type: APIReference
  url: https://optionsahoy.com/for-agents/api
- group: start
  title: ''
  type: GettingStarted
  url: https://optionsahoy.com/use-from-ai-assistants
- group: operate
  title: ''
  type: Support
  url: https://github.com/AlvisoOculus/optionsahoy-mcp/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AlvisoOculus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optionsahoy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optionsahoy.com/privacy
- group: auth
  href: https://artifacts.apis.io/optionsahoy-com/well-known/optionsahoy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/optionsahoy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/optionsahoy-com/well-known/optionsahoy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optionsahoy-com-well-known.yml
- group: other
  title: ''
  type: ContentSignal
  url: https://optionsahoy.com/robots.txt
- group: agent
  href: https://artifacts.apis.io/optionsahoy-com/llms/optionsahoy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optionsahoy-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://optionsahoy.com/llms.txt
- group: other
  href: https://artifacts.apis.io/optionsahoy-com/a2a/optionsahoy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/optionsahoy-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/optionsahoy-com/mcp/optionsahoy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/optionsahoy-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/optionsahoy-com/mcp/optionsahoy-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/optionsahoy-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/optionsahoy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/optionsahoy-com/packages/optionsahoy-com-packages.yml
  title: ''
  type: Packages
  url: packages/optionsahoy-com-packages.yml
- group: build
  href: https://artifacts.apis.io/optionsahoy-com/packages/optionsahoy-com-packages.yml
  title: ''
  type: SDKs
  url: packages/optionsahoy-com-packages.yml
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/conventions/optionsahoy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optionsahoy-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/conventions/optionsahoy-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/optionsahoy-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/errors/optionsahoy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optionsahoy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/data-model/optionsahoy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optionsahoy-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/optionsahoy-com/overlays/optionsahoy-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optionsahoy-com-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/conformance/optionsahoy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optionsahoy-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/lifecycle/optionsahoy-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optionsahoy-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/optionsahoy-com/changelog/optionsahoy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/optionsahoy-com-changelog.yml
- group: operate
  title: Recently shipped (provider-hosted)
  type: ChangeLog
  url: https://optionsahoy.com/for-agents
- group: commercial
  href: https://artifacts.apis.io/optionsahoy-com/plans/optionsahoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optionsahoy-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/optionsahoy-com/rate-limits/optionsahoy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optionsahoy-com-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/optionsahoy-com/sandbox/optionsahoy-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/optionsahoy-com-sandbox.yml
- group: other
  title: ''
  type: Playground
  url: https://optionsahoy.com/for-agents#try-it
- group: design
  href: https://artifacts.apis.io/optionsahoy-com/components/optionsahoy-com-components.yml
  title: ''
  type: Components
  url: components/optionsahoy-com-components.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://optionsahoy.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://optionsahoy.com/privacy
- group: auth
  href: https://artifacts.apis.io/optionsahoy-com/authentication/optionsahoy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optionsahoy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/optionsahoy-com/security/optionsahoy-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/optionsahoy-com-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/optionsahoy-com/terms/optionsahoy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/optionsahoy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/optionsahoy-com/privacy/optionsahoy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/optionsahoy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/optionsahoy-com/eligibility/optionsahoy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/optionsahoy-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/optionsahoy-com/ai-preferences/optionsahoy-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/optionsahoy-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/optionsahoy-com/data-license/optionsahoy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/optionsahoy-com-data-license.yml
created: '2026-09-19'
description: 'AlphaLatitude Inc. is a Sunnyvale, California C-corporation (founded March 2026) that builds OptionsAhoy, an equity-compensation optimization product for individual investors: multi-year, multi-state tax planning for incentive stock options and the alternative minimum tax, non-qualified stock options, restricted stock units, qualified small business stock, single-stock concentration, protective-put and collar hedging, and selling equity to fund a cash goal. The paid platform is an invite-only beta; the eight calculators behind it are published free and keyless as in-browser tools and as three agent surfaces on one host — an 11-operation OpenAPI 3.1.0 REST API at https://optionsahoy.com/api/v1, a remote MCP server at https://optionsahoy.com/mcp (eight annotated tools, also shipped as the optionsahoy-mcp npm stdio package and a Claude Desktop bundle), and an A2A 0.3.0 agent card at /.well-known/agent-card.json with eight skills. The engine is deterministic (no model inference)
  and the provider publishes a verification page reproducing its federal and state tax math against IRS Rev. Proc. 2025-32, PSL Tax-Calculator and OpenTaxSolver.'
finops:
- has_sources: true
  method: derived
  name: OptionsAhoy Finops
  primary_unit: ''
  service_category: ''
  slug: optionsahoy-com-finops
  template: true
image: https://optionsahoy.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: OptionsAhoy operates ONE remote MCP server at https://optionsahoy.com/mcp — the same Cloudflare Pages host as its website, OpenAPI and A2A endpoint — and ALSO ships the identical server as a local std
  name: OptionsAhoy MCP Server
  slug: optionsahoy-com-mcp-yml
modified: '2026-09-19'
name: OptionsAhoy
nav: Providers
network: true
overview: 'OptionsAhoy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Concentration API, Discovery API, Equity Funding API, and 8 more. Tagged areas include Equity Compensation, Tax, Stock Options, Financial Planning, and Personal Finance.


  The OptionsAhoy catalog on APIs.io includes 1 Spectral governance ruleset.


  OptionsAhoy''s developer surface includes pricing, documentation, API reference, getting-started guide, support, changelog, sandbox, and 41 more developer resources.'
plans:
- name: OptionsAhoy Plans Pricing
  plan_count: 0
  slug: optionsahoy-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: OptionsAhoy Rate Limits
  slug: optionsahoy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: OptionsAhoy API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 1
  slug: optionsahoy-com-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.01
  coverage:
    artifact_dirs: 40
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 63.6
    developer_ergonomics: 74.4
    discoverability: 85.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.0
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/optionsahoy-com/optionsahoy-com-2026-10-11T112143.png
security:
- kind: authentication
  name: OptionsAhoy Authentication
  slug: optionsahoy-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: OptionsAhoy Domain Security
  slug: optionsahoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OptionsAhoy Vulnerability Disclosure
  slug: optionsahoy-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: equity-comp-tax
  slug: optionsahoy-com-equity-comp-tax-skill
  url: https://artifacts.apis.io/optionsahoy-com/skills/optionsahoy-com-equity-comp-tax-skill.md
- name: equity-comp-tax
  slug: optionsahoy-com-equity-comp-tax-subagent
  url: https://artifacts.apis.io/optionsahoy-com/skills/optionsahoy-com-equity-comp-tax-subagent.md
- name: equity-plan
  slug: optionsahoy-com-equity-plan-skill
  url: https://artifacts.apis.io/optionsahoy-com/skills/optionsahoy-com-equity-plan-skill.md
- name: plan-equity-portfolio
  slug: optionsahoy-com-plan-equity-portfolio-skill
  url: https://artifacts.apis.io/optionsahoy-com/skills/optionsahoy-com-plan-equity-portfolio-skill.md
slug: optionsahoy-com
tags:
- Equity Compensation
- Tax
- Stock Options
- Financial Planning
- Personal Finance
- Fintech
- Calculators
- MCP
- A2A
- Agent-Native
- United States
website: https://optionsahoy.com/
---
