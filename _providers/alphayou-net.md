---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AlphaYou Agentic Access
  operation_count: 41
  slug: alphayou-net-agentic-access
  summary_line: 41 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.alphayou.net
  baseurl_source: declared
  description: 'Read-only US stock and Hyperliquid research: 8-K disclosures, insider trades and clusters, fund holdings and changes, earnings, financials, macro, futures positioning, smart money and wallet analysis.'
  name: AlphaYou API
  slug: alphayou-net-alphayou-api
- baseURL: https://app.alphayou.net
  baseurl_source: declared
  description: Keyless read access to AlphaYou baskets, the consensus vault and strategy definitions on Hyperliquid.
  name: AlphaYou Products API
  slug: alphayou-net-products-api
- baseURL: https://app.alphayou.net
  baseurl_source: declared
  description: Keyless read access to scored Hyperliquid traders, their positions, asset positioning and backtests.
  name: AlphaYou Traders API
  slug: alphayou-net-traders-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/alphayou-net/overlays/alphayou-net-alphayou-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alphayou-net-alphayou-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/alphayou-net/rate-limits/alphayou-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alphayou-net-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/components/alphayou-net-components.yml
  title: ''
  type: Components
  url: components/alphayou-net-components.yml
- group: operate
  href: https://artifacts.apis.io/alphayou-net/changelog/alphayou-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alphayou-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/conventions/alphayou-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphayou-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alphayou-net/scopes/alphayou-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alphayou-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/lifecycle/alphayou-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alphayou-net-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/a2a/alphayou-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alphayou-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/well-known/alphayou-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphayou-net-well-known.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/integrations/alphayou-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alphayou-net-integration-edges.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vanshb95
- group: other
  href: https://artifacts.apis.io/alphayou-net/capabilities/alphayou-net-capability-edges.yml
  title: AlphaYou Business Capability Map
  type: X-CapabilityMap
  url: capabilities/alphayou-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/json-ld/alphayou-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alphayou-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/alphayou-net/data-model/alphayou-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alphayou-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/mcp/alphayou-net-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alphayou-net-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/packages/alphayou-net-packages.yml
  title: ''
  type: SDKs
  url: packages/alphayou-net-packages.yml
- group: build
  href: https://artifacts.apis.io/alphayou-net/packages/alphayou-net-packages.yml
  title: ''
  type: Packages
  url: packages/alphayou-net-packages.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/agentic-access/alphayou-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alphayou-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/rules/alphayou-net-rules.yml
  title: ''
  type: Spectral
  url: rules/alphayou-net-rules.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/vocabulary/alphayou-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alphayou-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/errors/alphayou-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alphayou-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alphayou-net/conformance/alphayou-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphayou-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/llms/alphayou-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphayou-net-llms.txt
- group: other
  href: https://artifacts.apis.io/alphayou-net/hosts/alphayou-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alphayou-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/vendors/alphayou-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alphayou-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.alphayou.net/terms
- group: company
  title: ''
  type: Newsroom
  url: https://alphayou.net/news
- group: company
  title: ''
  type: Blog
  url: https://app.alphayou.net/blog
- group: docs
  title: ''
  type: APIReference
  url: https://alphayou.net/developers
- group: auth
  href: https://artifacts.apis.io/alphayou-net/authentication/alphayou-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphayou-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alphayou-net/security/alphayou-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphayou-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphayou.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://alphayou.net/pricing
- group: commercial
  href: https://artifacts.apis.io/alphayou-net/terms/alphayou-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphayou-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/privacy/alphayou-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphayou-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alphayou-net/eligibility/alphayou-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alphayou-net-eligibility.yml
- group: agent
  href: https://artifacts.apis.io/alphayou-net/mcp/alphayou-net-mcp.yml
  title: AlphaYou API and MCP (keyed)
  type: MCPServer
  url: mcp/alphayou-net-mcp.yml
- group: agent
  title: Hosted keyed MCP endpoint
  type: MCPServer
  url: https://api.alphayou.net/api/v1/mcp
- group: agent
  href: https://artifacts.apis.io/alphayou-net/mcp/alphayou-net-market-mcp.yml
  title: AlphaYou market research (keyless)
  type: MCPServer
  url: mcp/alphayou-net-market-mcp.yml
- group: agent
  title: Hosted keyless MCP endpoint
  type: MCPServer
  url: https://alphayou.net/api/mcp/market
- group: commercial
  href: https://artifacts.apis.io/alphayou-net/plans/alphayou-net-api-plans.yml
  title: API and MCP plans
  type: Plans
  url: plans/alphayou-net-api-plans.yml
- group: commercial
  href: https://artifacts.apis.io/alphayou-net/plans/alphayou-net-plans-pricing.yml
  title: Consumer research plans
  type: Plans
  url: plans/alphayou-net-plans-pricing.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alphayou.net/legal/privacy
- group: commercial
  title: Trading app privacy policy
  type: PrivacyPolicy
  url: https://app.alphayou.net/privacy
- group: commercial
  title: API terms
  type: TermsOfService
  url: https://alphayou.net/legal/api-terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alphayou.net/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alphayou.net/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alphayou.net/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alphayou.net/api-reference
- group: operate
  title: ''
  type: Support
  url: https://docs.alphayou.net/api/support
- group: start
  title: Create a free API key
  type: SignUp
  url: https://alphayou.net/developers
- group: start
  title: ''
  type: Login
  url: https://app.alphayou.net/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.alphayou.net/api/changelog
- group: company
  title: ''
  type: Blog
  url: https://alphayou.net/blog
- group: build
  title: Claude plugin
  type: SourceCode
  url: https://github.com/vanshb95/alphayou-claude-plugin
- group: build
  title: Claude and ChatGPT connectors
  type: Integrations
  url: https://alphayou.net/connectors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alphayou.net/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://alphayou.net/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://alphayou.net/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://alphayou.net/legal/privacy
created: '2026-10-29'
description: AlphaYou publishes read-only US stock research drawn from public filings, including SEC Form 4 insider trades, 8-K disclosures and 13F fund holdings, alongside Hyperliquid trader and position data. Developers reach it through a REST API and a hosted MCP server that share one API key, with a free plan, an MCP / API Pro plan and a Business plan. A separate MCP server for market research needs no key, and Python and npm packages are published. The API and MCP tools cannot trade. The consumer app adds alerts, stock reports and user-directed manual and copy trading on Hyperliquid.
image: https://alphayou.net/opengraph-image
json_schemas:
- name: TraderDetail
  property_count: 1
  slug: alphayou-net-trader-detail
- name: TraderFeed
  property_count: 4
  slug: alphayou-net-trader-feed
- name: TraderMeta
  property_count: 4
  slug: alphayou-net-trader-meta
jsonld:
- class_count: 5
  name: Alphayou Net Context
  property_count: 39
  slug: alphayou-net-context
layout: provider
mcp_servers:
- description: 'Hosted keyed MCP server over the same read-only research datasets as the REST API: SEC filings, insider trades, fund holdings, earnings, macro and Hyperliquid positions. It cannot trade, sign or move '
  name: AlphaYou API and MCP (keyed)
  slug: alphayou
- description: 'Keyless, read-only MCP server: smart money on US stocks (Congress, insiders, funds), SEC financials, earnings, macro and scored Hyperliquid wallets, with source links.'
  name: AlphaYou market research (keyless)
  slug: alphayou-market-intelligence
modified: '2026-12-24'
name: AlphaYou
nav: Providers
network: true
overview: 'AlphaYou publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Products API, Traders API, and 1 more. Tagged areas include Finance, Stock Research, Trading Tools, Market Analytics, and Alerts.


  The AlphaYou catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AlphaYou''s developer surface includes changelog, engineering blog, API reference, authentication, pricing, documentation, getting-started guide, and 54 more developer resources.'
plans:
- name: AlphaYou Api Plans
  plan_count: 3
  slug: alphayou-net-api-plans
- name: AlphaYou Plans Pricing
  plan_count: 2
  slug: alphayou-net-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 13
  name: AlphaYou Rate Limits
  slug: alphayou-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: AlphaYou API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 5
  slug: alphayou-net-rules
scopes:
- name: AlphaYou Scopes
  scope_count: 1
  slug: alphayou-net-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 20.6
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.16
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.6
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 69.8
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alphayou-net/alphayou-net-2026-11-03T120720.png
security:
- kind: authentication
  name: AlphaYou Authentication
  slug: alphayou-net-authentication
  summary_line: apiKey/http/oauth2/none · 4 schemes
- kind: domain-security
  name: AlphaYou Domain Security
  slug: alphayou-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: getting-started
  slug: alphayou-net-getting-started
  url: https://artifacts.apis.io/alphayou-net/skills/alphayou-net-getting-started.md
- name: mirrortrade
  slug: alphayou-net-mirrortrade
  url: https://artifacts.apis.io/alphayou-net/skills/alphayou-net-mirrortrade.md
- name: research-hyperliquid-traders
  slug: alphayou-net-research-hyperliquid-traders
  url: https://artifacts.apis.io/alphayou-net/skills/alphayou-net-research-hyperliquid-traders.md
- name: track-insiders-and-funds
  slug: alphayou-net-track-insiders-and-funds
  url: https://artifacts.apis.io/alphayou-net/skills/alphayou-net-track-insiders-and-funds.md
slug: alphayou-net
tags:
- Finance
- Stock Research
- Trading Tools
- Market Analytics
- Alerts
- SEC Filings
- MCP
website: https://alphayou.net/
---
