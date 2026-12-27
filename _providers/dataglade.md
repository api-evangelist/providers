---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dataglade Agentic Access
  operation_count: 19
  slug: dataglade-agentic-access
  summary_line: 19 operations
api_count: 2
apis:
- baseURL: https://api.dataglade.com
  baseurl_source: declared
  description: The Equities API from Dataglade, for equities.
  name: Dataglade Equities API
  slug: dataglade-equities-api
- baseURL: https://api.dataglade.com
  baseurl_source: declared
  description: The Holdings API from Dataglade, for holdings.
  name: Dataglade Holdings API
  slug: dataglade-holdings-api
- baseURL: https://api.dataglade.com
  baseurl_source: declared
  description: The Status API from Dataglade, for status.
  name: Dataglade Status API
  slug: dataglade-status-api
- baseURL: https://api.dataglade.com
  baseurl_source: declared
  description: The Yields API from Dataglade, for yields.
  name: Dataglade Yields API
  slug: dataglade-yields-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/dataglade/agentic-access/dataglade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dataglade-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dataglade/rules/dataglade-rules.yml
  title: ''
  type: Spectral
  url: rules/dataglade-rules.yml
- group: design
  href: https://artifacts.apis.io/dataglade/json-ld/dataglade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dataglade-context.jsonld
- group: design
  href: https://artifacts.apis.io/dataglade/vocabulary/dataglade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dataglade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dataglade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dataglade/data-model/dataglade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dataglade-data-model.yml
- group: design
  href: https://artifacts.apis.io/dataglade/conventions/dataglade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dataglade-conventions.yml
- group: design
  href: https://artifacts.apis.io/dataglade/lifecycle/dataglade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dataglade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dataglade/errors/dataglade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dataglade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dataglade/conformance/dataglade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataglade-conformance.yml
- group: other
  href: https://artifacts.apis.io/dataglade/overlays/dataglade-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dataglade-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dataglade/llms/dataglade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataglade-llms.txt
- group: build
  href: https://artifacts.apis.io/dataglade/mcp/dataglade-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dataglade-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dataglade/mcp/dataglade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dataglade-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dataglade/well-known/dataglade-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dataglade-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/dataglade/well-known/dataglade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dataglade-well-known.yml
- group: other
  href: https://artifacts.apis.io/dataglade/hosts/dataglade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataglade-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataglade/vendors/dataglade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataglade-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dataglade/authentication/dataglade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dataglade-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dataglade/security/dataglade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataglade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dataglade.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dataglade.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dataglade.com/auth
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dataglade.com/equities/get-latest-quote
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dataglade.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/dataglade
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dataglade
created: '2026-12-15'
description: Dataglade is a market intelligence company that provides financial data, market insights and AI (GladeAI) to hedge funds, wealth managers, investment banks, fintechs and individual traders. Its terminal covers company fundamentals that link back to their source filings, analyst estimates, earnings results, call summaries and transcripts, live options flow and insider trades. The Dataglade API offers bearer-token access to equity quotes, historical prices, fundamentals, earnings, segment KPIs, transcripts, ownership and ETF holdings data, with API keys issued by contacting the company. Backed by Y Combinator.
image: https://dataglade.com/favicon.ico
json_schemas:
- name: ResponseModel[List[DebtHolding]]
  property_count: 3
  slug: dataglade-response-model-list-debt-holding
- name: ResponseModel[List[Earnings]]
  property_count: 3
  slug: dataglade-response-model-list-earnings
- name: ResponseModel[List[InsiderTrade]]
  property_count: 3
  slug: dataglade-response-model-list-insider-trade
- name: ResponseModel[List[Metric]]
  property_count: 3
  slug: dataglade-response-model-list-metric
- name: ResponseModel[List[TimeInterval]]
  property_count: 3
  slug: dataglade-response-model-list-time-interval
- name: ResponseModel[List[Union[BalanceSheet, CashFlowStatement, IncomeStatement, AllFundamentals]]]
  property_count: 3
  slug: dataglade-response-model-list-union-balance-sheet-cash-flow-statement-income-statement-all-fundamentals
jsonld:
- class_count: 26
  name: Dataglade Context
  property_count: 159
  slug: dataglade-context
layout: provider
mcp_servers:
- description: Dataglade's documentation site (Fern) advertises an MCP server in its llms.txt and on every markdown docs page ("For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at htt
  name: Dataglade Docs MCP Server
  slug: dataglade-docs-mcp-server
modified: '2026-12-15'
name: Dataglade
nav: Providers
network: true
overview: 'Dataglade publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Equities API, Holdings API, Status API, and 1 more. Tagged areas include Company, Financial Data, Market Data, Stocks, and Fundamentals.


  The Dataglade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dataglade''s developer surface includes authentication, documentation, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: Dataglade Plans Pricing
  plan_count: 0
  slug: dataglade-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Dataglade Rate Limits
  slug: dataglade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Dataglade API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: dataglade-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 20.6
      score: 23.4
      weight: 0.15
    base: 41.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.4
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Dataglade Authentication
  slug: dataglade-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dataglade Domain Security
  slug: dataglade-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: dataglade-earnings-call-research
  slug: dataglade-earnings-call-research
  url: https://artifacts.apis.io/dataglade/skills/dataglade-earnings-call-research.md
- name: dataglade-equity-snapshot
  slug: dataglade-equity-snapshot
  url: https://artifacts.apis.io/dataglade/skills/dataglade-equity-snapshot.md
- name: dataglade-ownership-and-holdings
  slug: dataglade-ownership-and-holdings
  url: https://artifacts.apis.io/dataglade/skills/dataglade-ownership-and-holdings.md
- name: dataglade-rates-curve
  slug: dataglade-rates-curve
  url: https://artifacts.apis.io/dataglade/skills/dataglade-rates-curve.md
slug: dataglade
tags:
- Company
- Financial Data
- Market Data
- Stocks
- Fundamentals
- Earnings
- Artificial Intelligence
- Investment Research
website: https://dataglade.com/
---
