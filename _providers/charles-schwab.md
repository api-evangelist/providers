---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Charles Schwab Agentic Access
  operation_count: 18
  slug: charles-schwab-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.schwabapi.com/trader/v1
  baseurl_source: declared
  description: Linked brokerage accounts, balances, and positions
  name: Charles Schwab Accounts API
  slug: charles-schwab-accounts-api
- baseURL: https://api.schwabapi.com/marketdata/v1
  baseurl_source: contract
  description: Instrument metadata search
  name: Charles Schwab Instruments API
  slug: charles-schwab-instruments-api
- baseURL: https://api.schwabapi.com/marketdata/v1
  baseurl_source: contract
  description: Market hours by product
  name: Charles Schwab Market Hours API
  slug: charles-schwab-market-hours-api
- baseURL: https://api.schwabapi.com/marketdata/v1
  baseurl_source: contract
  description: Top movers within indexes
  name: Charles Schwab Movers API
  slug: charles-schwab-movers-api
- baseURL: https://api.schwabapi.com/marketdata/v1
  baseurl_source: contract
  description: Option chain and expiration data
  name: Charles Schwab Options API
  slug: charles-schwab-options-api
- baseURL: https://api.schwabapi.com/trader/v1
  baseurl_source: declared
  description: Place, retrieve, and cancel orders
  name: Charles Schwab Orders API
  slug: charles-schwab-orders-api
- baseURL: https://api.schwabapi.com/marketdata/v1
  baseurl_source: contract
  description: Historical price candles
  name: Charles Schwab Price History API
  slug: charles-schwab-price-history-api
- baseURL: https://api.schwabapi.com/marketdata/v1
  baseurl_source: contract
  description: Real-time and delayed quote data
  name: Charles Schwab Quotes API
  slug: charles-schwab-quotes-api
- baseURL: https://api.schwabapi.com/trader/v1
  baseurl_source: declared
  description: Account transaction history
  name: Charles Schwab Transactions API
  slug: charles-schwab-transactions-api
- baseURL: https://api.schwabapi.com/trader/v1
  baseurl_source: declared
  description: User account preferences and metadata
  name: Charles Schwab User Preferences API
  slug: charles-schwab-user-preferences-api
artifact_total: 37
collections:
- collection_type: open
  name: Charles Schwab Market Data Accounts API
  slug: open-charles-schwab-accounts-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Instruments API
  slug: open-charles-schwab-instruments-api
- collection_type: open
  name: Charles Schwab Market Data API
  slug: open-charles-schwab-market-data-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Market Hours API
  slug: open-charles-schwab-market-hours-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Movers API
  slug: open-charles-schwab-movers-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Options API
  slug: open-charles-schwab-options-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Orders API
  slug: open-charles-schwab-orders-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Price History API
  slug: open-charles-schwab-price-history-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Quotes API
  slug: open-charles-schwab-quotes-api
- collection_type: open
  name: Charles Schwab Trader API
  slug: open-charles-schwab-trader-api
- collection_type: open
  name: Charles Schwab Market Data Accounts Transactions API
  slug: open-charles-schwab-transactions-api
- collection_type: open
  name: Charles Schwab Market Data Accounts User Preferences API
  slug: open-charles-schwab-user-preferences-api
common:
- group: agent
  href: https://artifacts.apis.io/charles-schwab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Login
  url: https://client.schwab.com/Login/SignOn/CustomerCenterLogin.aspx
- group: design
  href: https://artifacts.apis.io/charles-schwab/rules/charles-schwab-rules.yml
  title: ''
  type: Spectral
  url: rules/charles-schwab-rules.yml
- group: design
  href: https://artifacts.apis.io/charles-schwab/rules/charles-schwab-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/charles-schwab-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/charles-schwab/vocabulary/charles-schwab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/charles-schwab-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/charles-schwab/data-model/charles-schwab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/charles-schwab-data-model.yml
- group: auth
  href: https://artifacts.apis.io/charles-schwab/security/charles-schwab-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/charles-schwab-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/charles-schwab/conformance/charles-schwab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/charles-schwab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/charles-schwab/well-known/charles-schwab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/charles-schwab-well-known.yml
- group: other
  href: https://artifacts.apis.io/charles-schwab/hosts/charles-schwab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/charles-schwab-hosts.yml
- group: build
  href: https://artifacts.apis.io/charles-schwab/integrations/charles-schwab-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/charles-schwab-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/charles-schwab/vendors/charles-schwab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/charles-schwab-vendors.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/charles-schwab/overview
- group: commercial
  href: https://artifacts.apis.io/charles-schwab/plans/charles-schwab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charles-schwab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charles-schwab/rate-limits/charles-schwab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charles-schwab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charles-schwab/finops/charles-schwab-finops.yml
  title: ''
  type: FinOps
  url: finops/charles-schwab-finops.yml
- group: other
  href: https://artifacts.apis.io/charles-schwab/capabilities/charles-schwab-capability-edges.yml
  title: Charles Schwab Business Capability Map
  type: CapabilityMap
  url: capabilities/charles-schwab-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/charles-schwab/agentic-access/charles-schwab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charles-schwab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charles-schwab/security/charles-schwab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/charles-schwab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/charles-schwab/security/charles-schwab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charles-schwab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/charles-schwab/authentication/charles-schwab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charles-schwab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/charles-schwab/scopes/charles-schwab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/charles-schwab-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charles-schwab
- group: company
  title: ''
  type: Website
  url: https://www.schwab.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.schwab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.schwab.com/user-guides
- group: auth
  title: ''
  type: Authentication
  url: https://developer.schwab.com/user-guides/get-started/authenticate-with-oauth
- group: start
  title: ''
  type: Signup
  url: https://developer.schwab.com/register
- group: other
  title: ''
  type: Dashboard
  url: https://developer.schwab.com/dashboard
- group: operate
  title: ''
  type: Support
  url: https://developer.schwab.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.schwab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.schwab.com/legal/online-privacy
- group: design
  href: https://artifacts.apis.io/charles-schwab/json-ld/charles-schwab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/charles-schwab-context.jsonld
- group: docs
  href: https://artifacts.apis.io/charles-schwab/json-schema/charles-schwab-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charles-schwab-account-schema.json
- group: docs
  href: https://artifacts.apis.io/charles-schwab/json-schema/charles-schwab-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charles-schwab-order-schema.json
- group: docs
  href: https://artifacts.apis.io/charles-schwab/json-schema/charles-schwab-quote-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charles-schwab-quote-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.schwab.com/llms.txt
created: '2026-03-21'
description: Charles Schwab is a financial services company providing brokerage, banking, asset management, and financial advisory services to individual investors and independent investment advisors. The Schwab Developer Portal exposes Trader APIs that let registered applications access account balances, positions, and orders, place equity and option trades, and consume real-time and historical market data through OAuth 2.0-secured REST endpoints.
finops:
- has_sources: true
  method: generated
  name: Charles Schwab Finops
  primary_unit: ''
  service_category: Financial Services / Brokerage
  slug: charles-schwab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charles-schwab.png
json_schemas:
- name: Schwab Account
  property_count: 7
  slug: charles-schwab-account
- name: Schwab Order
  property_count: 12
  slug: charles-schwab-order
- name: Schwab Quote
  property_count: 11
  slug: charles-schwab-quote
jsonld:
- class_count: 0
  name: Charles Schwab Context
  property_count: 5
  slug: charles-schwab-context
layout: provider
modified: '2026-05-19'
name: Charles Schwab
nav: Providers
network: true
overview: 'Charles Schwab publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Instruments API, Market Hours API, and 7 more. Tagged areas include Account, Banking, Brokerage, Financial Services, and Investing.


  The Charles Schwab catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Charles Schwab''s developer surface includes authentication, documentation, signup flow, support, and 33 more developer resources.'
plans:
- name: Charles Schwab Plans Pricing
  plan_count: 2
  slug: charles-schwab-plans-pricing
press:
- date: ''
  title: Charles Schwab Launches AI-Powered Capability That Helps ...
  url: https://pressroom.aboutschwab.com/press-releases/press-release/2026/Charles-Schwab-Launches-AI-Powered-Capability-That-Helps-Investors-Understand-Portfolio-Performance-and-Market-Activity/default.aspx
- date: ''
  title: Charles Schwab credits increased AI use with cost savings
  url: https://www.ciodive.com/news/charles-schwab-AI-cost-savings-knowledge-assistant/738188/
- date: ''
  title: Charles Schwab
  url: https://www.facebook.com/CharlesSchwab/posts/we-are-rolling-out-an-exciting-ai-powered-capability-for-investors-it-delivers-i/1364267489081281/
- date: ''
  title: Charles Schwab Corp. is planning to use artificial ...
  url: https://www.facebook.com/bloombergbusiness/posts/charles-schwab-corp-is-planning-to-use-artificial-intelligence-to-extend-benefit/1397432698909486/
- date: ''
  title: What to Know About Artificial Intelligence (AI)
  url: https://www.schwab.com/learn/story/what-to-know-about-artificial-intelligence-ai
random_paper: 15
rate_limits:
- limit_count: 3
  name: Charles Schwab Rate Limits
  slug: charles-schwab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Charles Schwab — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: charles-schwab-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Charles Schwab API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: charles-schwab-rules
scopes:
- name: Charles Schwab Scopes
  scope_count: 1
  slug: charles-schwab-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 20.4
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.12
  coverage:
    artifact_dirs: 35
    catalog_earned: 58.2
    catalog_earned_first_party: 0.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/charles-schwab/charles-schwab-2026-06-20T174236.png
security:
- kind: authentication
  name: Charles Schwab Authentication
  slug: charles-schwab-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Charles Schwab Domain Security
  slug: charles-schwab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Charles Schwab Vulnerability Disclosure
  slug: charles-schwab-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: charles-schwab-place-order
  slug: charles-schwab-place-order
  url: https://artifacts.apis.io/charles-schwab/skills/charles-schwab-place-order.md
slug: charles-schwab
tags:
- Account
- Banking
- Brokerage
- Financial Services
- Investing
- Market Data
- OAuth
- Order
- Trading
- Fortune 500
- Wealth Management
- Authentication
website: https://www.schwab.com
---
