---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: CPZ Lab Agentic Access
  operation_count: 31
  slug: cpz-lab-com-agentic-access
  summary_line: 31 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The accounts API from CPZ Lab — 1 operation(s) for accounts.
  name: CPZ Lab Accounts API
  slug: cpz-lab-com-accounts-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The actions API from CPZ Lab — 4 operation(s) for actions.
  name: CPZ Lab Actions API
  slug: cpz-lab-com-actions-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The backtests API from CPZ Lab — 2 operation(s) for backtests.
  name: CPZ Lab Backtests API
  slug: cpz-lab-com-backtests-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The cash API from CPZ Lab — 1 operation(s) for cash.
  name: CPZ Lab Cash API
  slug: cpz-lab-com-cash-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The data-files API from CPZ Lab — 2 operation(s) for data-files.
  name: CPZ Lab Data Files API
  slug: cpz-lab-com-data-files-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The me API from CPZ Lab — 1 operation(s) for me.
  name: CPZ Lab Me API
  slug: cpz-lab-com-me-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The order-approvals API from CPZ Lab — 2 operation(s) for order-approvals.
  name: CPZ Lab Order Approvals API
  slug: cpz-lab-com-order-approvals-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The orders API from CPZ Lab — 1 operation(s) for orders.
  name: CPZ Lab Orders API
  slug: cpz-lab-com-orders-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The positions API from CPZ Lab — 1 operation(s) for positions.
  name: CPZ Lab Positions API
  slug: cpz-lab-com-positions-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The risk-snapshots API from CPZ Lab — 1 operation(s) for risk-snapshots.
  name: CPZ Lab Risk Snapshots API
  slug: cpz-lab-com-risk-snapshots-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The strategies API from CPZ Lab — 2 operation(s) for strategies.
  name: CPZ Lab Strategies API
  slug: cpz-lab-com-strategies-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The transactions API from CPZ Lab — 1 operation(s) for transactions.
  name: CPZ Lab Transactions API
  slug: cpz-lab-com-transactions-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The watchlist API from CPZ Lab — 2 operation(s) for watchlist.
  name: CPZ Lab Watchlist API
  slug: cpz-lab-com-watchlist-api
- baseURL: https://api-ai.cpz-lab.com/cpz
  baseurl_source: declared
  description: The webhooks API from CPZ Lab — 1 operation(s) for webhooks.
  name: CPZ Lab Webhooks API
  slug: cpz-lab-com-webhooks-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/cpz-lab-com/capabilities/cpz-lab-com-capability-edges.yml
  title: CPZ Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/cpz-lab-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cpz-lab-com/overlays/cpz-lab-com-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cpz-lab-com-accounts-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cpz-lab-com/integrations/cpz-lab-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cpz-lab-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cpz-lab-com/agentic-access/cpz-lab-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cpz-lab-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cpz-lab-com/rate-limits/cpz-lab-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cpz-lab-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cpz-lab-com/plans/cpz-lab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cpz-lab-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/rules/cpz-lab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cpz-lab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/json-ld/cpz-lab-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cpz-lab-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/vocabulary/cpz-lab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cpz-lab-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cpz-lab-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/data-model/cpz-lab-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cpz-lab-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/cpz-lab-com/cli/cpz-lab-com-cli.yml
  title: ''
  type: CLI
  url: cli/cpz-lab-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/cpz-lab-com/changelog/cpz-lab-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cpz-lab-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/conventions/cpz-lab-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cpz-lab-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/conventions/cpz-lab-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cpz-lab-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/cpz-lab-com/sandbox/cpz-lab-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cpz-lab-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/lifecycle/cpz-lab-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cpz-lab-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/errors/cpz-lab-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cpz-lab-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/errors/cpz-lab-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cpz-lab-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cpz-lab-com/conformance/cpz-lab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cpz-lab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cpz-lab-com/llms/cpz-lab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cpz-lab-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cpz-lab-com/mcp/cpz-lab-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cpz-lab-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cpz-lab-com/mcp/cpz-lab-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cpz-lab-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cpz-lab-com/well-known/cpz-lab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cpz-lab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cpz-lab-com/hosts/cpz-lab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cpz-lab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cpz-lab-com/vendors/cpz-lab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cpz-lab-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cpz-lab-com/packages/cpz-lab-com-packages.yml
  title: ''
  type: Packages
  url: packages/cpz-lab-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CPZ-Lab
- group: auth
  href: https://artifacts.apis.io/cpz-lab-com/authentication/cpz-lab-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cpz-lab-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cpz-lab-com/scopes/cpz-lab-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cpz-lab-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cpz-lab-com/security/cpz-lab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpz-lab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cpz-lab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ai.cpz-lab.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ai.cpz-lab.com/docs/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://ai.cpz-lab.com/docs/sdk/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://ai.cpz-lab.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://ai.cpz-lab.com/blog
- group: company
  title: ''
  type: Newsletter
  url: https://cpzlab.substack.com/
- group: start
  title: ''
  type: SignUp
  url: https://ai.cpz-lab.com/auth?tab=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai.cpz-lab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai.cpz-lab.com/privacy
- group: start
  title: ''
  type: Login
  url: https://ai.cpz-lab.com/auth
- group: agent
  title: ''
  type: LLMsTxt
  url: https://ai.cpz-lab.com/llms.txt
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/cpz-ai/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/62jwwAU7tv
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cpz-ltd
- group: auth
  title: ''
  type: Security
  url: https://ai.cpz-lab.com/security
- group: company
  title: ''
  type: AboutUs
  url: https://ai.cpz-lab.com/about
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cpz-lab/cpzai-plugin
created: '2026-11-04'
description: CPZ Lab (CPZ Ltd) builds CPZAI, an AI-native systematic trading operating system that brings research, strategy development, backtesting, risk management and live execution into one platform. It includes a Python strategy IDE (Builder), Simons, an AI quantitative strategist with Ask, Agent and Debug modes, multi-broker paper and live execution (Alpaca, IBKR), a Rust execution engine, risk analytics (VaR, Monte Carlo, stress testing) and multi-asset market data. Developers reach it through a REST API (base URL https://api-ai.cpz-lab.com/cpz, X-CPZ-Key / X-CPZ-Secret headers), the cpz-ai Python SDK on PyPI and a documented MCP server at https://mcp.cpz-lab.com/mcp.
image: https://ai.cpz-lab.com/og-image.png
json_schemas:
- name: Account
  property_count: 7
  slug: cpz-lab-com-account
- name: Backtest
  property_count: 5
  slug: cpz-lab-com-backtest
- name: CashAccount
  property_count: 14
  slug: cpz-lab-com-cash-account
- name: DataFile
  property_count: 6
  slug: cpz-lab-com-data-file
- name: OrderApproval
  property_count: 13
  slug: cpz-lab-com-order-approval
- name: Order
  property_count: 9
  slug: cpz-lab-com-order
- name: Position
  property_count: 6
  slug: cpz-lab-com-position
- name: RiskSnapshot
  property_count: 6
  slug: cpz-lab-com-risk-snapshot
- name: Strategy
  property_count: 8
  slug: cpz-lab-com-strategy
- name: Transaction
  property_count: 15
  slug: cpz-lab-com-transaction
- name: User
  property_count: 3
  slug: cpz-lab-com-user
- name: WatchlistItem
  property_count: 4
  slug: cpz-lab-com-watchlist-item
- name: WebhookCreate
  property_count: 4
  slug: cpz-lab-com-webhook-create
jsonld:
- class_count: 15
  name: Cpz Lab Com Context
  property_count: 55
  slug: cpz-lab-com-context
layout: provider
mcp_servers:
- description: Official hosted MCP server for CPZAI (Streamable HTTP). Tool names below are the provider-DOCUMENTED tool table (39 tools); tools/list was not observed because the server returns 401 without credentia
  name: CPZAI MCP Server
  slug: cpzai-mcp-server
modified: '2026-11-04'
name: CPZ Lab
nav: Providers
network: true
overview: 'CPZ Lab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Actions API, Backtests API, and 11 more. Tagged areas include Company, Trading, Algorithmic Trading, Quantitative Finance, and Backtesting.


  The CPZ Lab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CPZ Lab''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: CPZ Lab Plans Pricing
  plan_count: 3
  slug: cpz-lab-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: CPZ Lab Rate Limits
  slug: cpz-lab-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: CPZ Lab API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: cpz-lab-com-rules
scopes:
- name: CPZ Lab Scopes
  scope_count: 13
  slug: cpz-lab-com-scopes
  summary_line: 13 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 20.6
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.59
  coverage:
    artifact_dirs: 34
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CPZ Lab Authentication
  slug: cpz-lab-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: CPZ Lab Domain Security
  slug: cpz-lab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 10
skills:
- name: alpha-research
  slug: cpz-lab-com-alpha-research
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-alpha-research.md
- name: backtesting
  slug: cpz-lab-com-backtesting
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-backtesting.md
- name: compliance-and-recordkeeping
  slug: cpz-lab-com-compliance-and-recordkeeping
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-compliance-and-recordkeeping.md
- name: market-data
  slug: cpz-lab-com-market-data
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-market-data.md
- name: order-execution
  slug: cpz-lab-com-order-execution
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-order-execution.md
- name: portfolio-analytics
  slug: cpz-lab-com-portfolio-analytics
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-portfolio-analytics.md
- name: portfolio-optimization
  slug: cpz-lab-com-portfolio-optimization
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-portfolio-optimization.md
- name: risk-management
  slug: cpz-lab-com-risk-management
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-risk-management.md
- name: strategy-development
  slug: cpz-lab-com-strategy-development
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-strategy-development.md
- name: volatility-and-derivatives
  slug: cpz-lab-com-volatility-and-derivatives
  url: https://artifacts.apis.io/cpz-lab-com/skills/cpz-lab-com-volatility-and-derivatives.md
slug: cpz-lab-com
tags:
- Company
- Trading
- Algorithmic Trading
- Quantitative Finance
- Backtesting
- Risk Management
- Artificial Intelligence
- MCP
- Python SDK
website: https://cpz-lab.com/
---
