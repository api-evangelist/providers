---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Robinhood Agentic Access
  operation_count: 9
  slug: robinhood-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://trading.robinhood.com
  baseurl_source: declared
  description: Crypto trading account details and buying power.
  name: Robinhood Account API
  slug: robinhood-account-api
- baseURL: https://trading.robinhood.com
  baseurl_source: declared
  description: Current cryptocurrency positions.
  name: Robinhood Holdings API
  slug: robinhood-holdings-api
- baseURL: https://trading.robinhood.com
  baseurl_source: declared
  description: Best bid/ask quotes and estimated execution prices.
  name: Robinhood Market Data API
  slug: robinhood-market-data-api
- baseURL: https://trading.robinhood.com
  baseurl_source: declared
  description: Place, list, retrieve, and cancel crypto orders.
  name: Robinhood Orders API
  slug: robinhood-orders-api
- baseURL: https://trading.robinhood.com
  baseurl_source: declared
  description: Supported crypto trading pairs and their constraints.
  name: Robinhood Trading Pairs API
  slug: robinhood-trading-pairs-api
artifact_total: 17
collections:
- collection_type: open
  name: Robinhood Crypto Trading Account API
  slug: open-robinhood-account-api
- collection_type: open
  name: Robinhood Crypto Trading Account Holdings API
  slug: open-robinhood-holdings-api
- collection_type: open
  name: Robinhood Crypto Trading Account Market Data API
  slug: open-robinhood-market-data-api
- collection_type: open
  name: Robinhood Crypto Trading Account Orders API
  slug: open-robinhood-orders-api
- collection_type: open
  name: Robinhood Crypto Trading Account Trading Pairs API
  slug: open-robinhood-trading-pairs-api
common:
- group: other
  href: https://artifacts.apis.io/robinhood/capabilities/robinhood-capability-edges.yml
  title: Robinhood Business Capability Map
  type: CapabilityMap
  url: capabilities/robinhood-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/robinhood/security/robinhood-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/robinhood-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/robinhood
- group: auth
  href: https://artifacts.apis.io/robinhood/security/robinhood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robinhood-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robinhood.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.robinhood.com/crypto/trading/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.robinhood.com/crypto/trading/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.robinhood.com/crypto/trading/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.robinhood.com/crypto/trading/
- group: operate
  title: ''
  type: Support
  url: https://robinhood.com/us/en/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.robinhood.com
- group: company
  title: ''
  type: Blog
  url: https://newsroom.aboutrobinhood.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robinhoodmarkets
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robinhood.com/us/en/about/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robinhood.com/us/en/about/legal/
- group: auth
  href: https://artifacts.apis.io/robinhood/authentication/robinhood-authentication.yml
  title: ''
  type: Authentication
  url: authentication/robinhood-authentication.yml
- group: design
  href: https://artifacts.apis.io/robinhood/conventions/robinhood-conventions.yml
  title: ''
  type: Conventions
  url: conventions/robinhood-conventions.yml
- group: design
  href: https://artifacts.apis.io/robinhood/conventions/robinhood-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/robinhood-conventions.yml
- group: design
  href: https://artifacts.apis.io/robinhood/errors/robinhood-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/robinhood-problem-types.yml
- group: design
  href: https://artifacts.apis.io/robinhood/lifecycle/robinhood-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/robinhood-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/robinhood/well-known/robinhood-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robinhood-well-known.yml
- group: auth
  href: https://artifacts.apis.io/robinhood/well-known/robinhood-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/robinhood-security.txt
- group: agent
  href: https://artifacts.apis.io/robinhood/mcp/robinhood-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/robinhood-mcp.yml
- group: agent
  href: https://artifacts.apis.io/robinhood/llms/robinhood-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robinhood-llms.txt
- group: other
  href: https://artifacts.apis.io/robinhood/overlays/robinhood-crypto-trading-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/robinhood-crypto-trading-overlay.yaml
- group: design
  href: https://artifacts.apis.io/robinhood/conformance/robinhood-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robinhood-conformance.yml
- group: design
  href: https://artifacts.apis.io/robinhood/data-model/robinhood-data-model.yml
  title: ''
  type: DataModel
  url: data-model/robinhood-data-model.yml
- group: agent
  href: https://artifacts.apis.io/robinhood/agentic-access/robinhood-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robinhood-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/robinhood/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Robinhood Markets is a US financial-services company offering commission-free trading of stocks, ETFs, options, and cryptocurrency, plus retirement accounts, a cash/spending card, and 24-hour markets. For developers, Robinhood publishes the Crypto Trading API, a REST interface at trading.robinhood.com that lets an account holder view buying power and holdings, pull market data (best bid/ask and estimated fill prices), enumerate supported trading pairs, and place, retrieve, and cancel crypto orders (market, limit, stop-loss, and stop-limit). The API authenticates each request with an API key plus an Ed25519 request signature carried in the x-api-key, x-timestamp, and x-signature headers. Robinhood was added to the API Evangelist network as a VC-portfolio lead and enriched from its public developer surface.
image: https://robinhood.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Robinhood
nav: Providers
network: true
overview: 'Robinhood publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Holdings API, Market Data API, and 2 more. Tagged areas include Company, Fintech, Cryptocurrency, Trading, and Brokerage.


  The Robinhood catalog on APIs.io includes 1 Spectral governance ruleset.


  Robinhood''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 23 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Robinhood API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: robinhood-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.6
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/robinhood/robinhood-2026-08-17T081615.png
security:
- kind: authentication
  name: Robinhood Authentication
  slug: robinhood-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Robinhood Domain Security
  slug: robinhood-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Robinhood Vulnerability Disclosure
  slug: robinhood-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: Place a Robinhood crypto order
  slug: robinhood-place-crypto-order
  url: https://artifacts.apis.io/robinhood/skills/robinhood-place-crypto-order.md
- name: Review Robinhood crypto holdings and open orders
  slug: robinhood-review-portfolio
  url: https://artifacts.apis.io/robinhood/skills/robinhood-review-portfolio.md
slug: robinhood
tags:
- Company
- Fintech
- Cryptocurrency
- Trading
- Brokerage
- Investing
- Financial Services
website: https://robinhood.com
---
