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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Market News API Agentic Access
  operation_count: 25
  slug: goat-lighthouse-site-agentic-access
  summary_line: 25 operations · 1 acting
api_count: 1
apis:
- description: 'Remote MCP server over Streamable HTTP exposing the market news catalogue as tools: free catalogue, sample, supported-coin and pass-check tools, and paid news, announcement, market snapshot and archiv'
  name: Market News API MCP Server
  slug: market-news-mcp
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The catalysts API from Market News API, for catalysts.
  name: Market News API Catalysts API
  slug: goat-lighthouse-site-catalysts-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The Coins API from Market News API, for coins.
  name: Market News API Coins API
  slug: goat-lighthouse-site-coins-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The Free API from Market News API, for free.
  name: Market News API Free API
  slug: goat-lighthouse-site-free-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The health API from Market News API, for health.
  name: Market News API Health API
  slug: goat-lighthouse-site-health-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The news API from Market News API, for news.
  name: Market News API News API
  slug: goat-lighthouse-site-news-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The Pass API from Market News API, for pass.
  name: Market News API Pass API
  slug: goat-lighthouse-site-pass-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The streaming API from Market News API, for streaming.
  name: Market News API Streaming API
  slug: goat-lighthouse-site-streaming-api
- baseURL: https://goat-lighthouse.site
  baseurl_source: declared
  description: The verification API from Market News API, for verification.
  name: Market News API Verification API
  slug: goat-lighthouse-site-verification-api
artifact_total: 25
common:
- group: build
  href: https://artifacts.apis.io/goat-lighthouse-site/integrations/goat-lighthouse-site-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/goat-lighthouse-site-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/goat-lighthouse-site/agentic-access/goat-lighthouse-site-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goat-lighthouse-site-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/goat-lighthouse-site/plans/goat-lighthouse-site-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goat-lighthouse-site-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/rules/goat-lighthouse-site-rules.yml
  title: ''
  type: Spectral
  url: rules/goat-lighthouse-site-rules.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/json-ld/goat-lighthouse-site-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goat-lighthouse-site-context.jsonld
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/vocabulary/goat-lighthouse-site-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goat-lighthouse-site-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/goat-lighthouse-site/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/data-model/goat-lighthouse-site-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goat-lighthouse-site-data-model.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/conventions/goat-lighthouse-site-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goat-lighthouse-site-conventions.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/conventions/goat-lighthouse-site-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goat-lighthouse-site-conventions.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/lifecycle/goat-lighthouse-site-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goat-lighthouse-site-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/errors/goat-lighthouse-site-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goat-lighthouse-site-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goat-lighthouse-site/conformance/goat-lighthouse-site-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goat-lighthouse-site-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goat-lighthouse-site/llms/goat-lighthouse-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goat-lighthouse-site-llms.txt
- group: other
  href: https://artifacts.apis.io/goat-lighthouse-site/a2a/goat-lighthouse-site-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/goat-lighthouse-site-a2a.yml
- group: build
  href: https://artifacts.apis.io/goat-lighthouse-site/mcp/goat-lighthouse-site-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/goat-lighthouse-site-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/goat-lighthouse-site/well-known/goat-lighthouse-site-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goat-lighthouse-site-well-known.yml
- group: other
  href: https://artifacts.apis.io/goat-lighthouse-site/hosts/goat-lighthouse-site-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goat-lighthouse-site-hosts.yml
- group: other
  href: https://artifacts.apis.io/goat-lighthouse-site/vendors/goat-lighthouse-site-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/goat-lighthouse-site-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goat-lighthouse-site/authentication/goat-lighthouse-site-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goat-lighthouse-site-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goat-lighthouse-site/security/goat-lighthouse-site-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goat-lighthouse-site-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goat-lighthouse.site/
- group: docs
  title: ''
  type: Documentation
  url: https://goat-lighthouse.site/docs
- group: docs
  title: ''
  type: APIReference
  url: https://goat-lighthouse.site/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://goat-lighthouse.site/pricing
- group: operate
  title: ''
  type: Support
  url: https://goat-lighthouse.site/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goat-lighthouse.site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goat-lighthouse.site/privacy
- group: company
  title: ''
  type: Blog
  url: https://goat-lighthouse.site/journal
- group: start
  title: ''
  type: SignUp
  url: https://goat-lighthouse.site/buy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/takashidoyle/crypto-news-x402-examples
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://goat-lighthouse.site/privacy
created: '2026-12-23'
description: Market News API is an independent, pay-per-request market news service hosted at goat-lighthouse.site. It delivers deduplicated crypto, stock, forex, commodity and macro headlines plus Binance exchange announcements and listing events, each labelled with market, ticker, topic and event tags and an AI impact score on crypto prices. Access is paid in USDC per request over x402, by a 7-day or 30-day bearer pass, or through a RapidAPI listing, and the same catalogue is exposed as a remote MCP server, an A2A agent card, llms.txt and a Server-Sent Events stream, with Merkle proofs for verifying historical rows.
image: https://goat-lighthouse.site/logo.png
json_schemas:
- name: HealthResponse
  property_count: 8
  slug: goat-lighthouse-site-health-response
- name: MarketSnapshot
  property_count: 12
  slug: goat-lighthouse-site-market-snapshot
- name: MerkleRoot
  property_count: 9
  slug: goat-lighthouse-site-merkle-root
- name: Record
  property_count: 33
  slug: goat-lighthouse-site-record
- name: VerifyResponse
  property_count: 11
  slug: goat-lighthouse-site-verify-response
jsonld:
- class_count: 7
  name: Goat Lighthouse Site Context
  property_count: 67
  slug: goat-lighthouse-site-context
layout: provider
mcp_servers:
- description: ''
  name: Market News API MCP Server
  slug: mcp
modified: '2026-12-23'
name: Market News API
nav: Providers
network: true
overview: 'Market News API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Catalysts API, Coins API, Free API, and 6 more. Tagged areas include Company, News, Cryptocurrency, Market Data, and Financial News.


  The Market News API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Market News API''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, signup flow, and 25 more developer resources.'
plans:
- name: Market News API Plans Pricing
  plan_count: 15
  slug: goat-lighthouse-site-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Market News API Rate Limits
  slug: goat-lighthouse-site-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Market News API API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 6
    warn: 8
  slug: goat-lighthouse-site-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.93
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Market News API Authentication
  slug: goat-lighthouse-site-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Market News API Domain Security
  slug: goat-lighthouse-site-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: binance-listing-alerts
  slug: goat-lighthouse-site-binance-listing-alerts
  url: https://artifacts.apis.io/goat-lighthouse-site/skills/goat-lighthouse-site-binance-listing-alerts.md
- name: latest-market-news
  slug: goat-lighthouse-site-latest-market-news
  url: https://artifacts.apis.io/goat-lighthouse-site/skills/goat-lighthouse-site-latest-market-news.md
- name: verify-historical-row
  slug: goat-lighthouse-site-verify-historical-row
  url: https://artifacts.apis.io/goat-lighthouse-site/skills/goat-lighthouse-site-verify-historical-row.md
slug: goat-lighthouse-site
tags:
- Company
- News
- Cryptocurrency
- Market Data
- Financial News
- Sentiment Analysis
- x402
- MCP
- Binance
website: https://goat-lighthouse.site/
---
