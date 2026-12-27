---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Algoum Agentic Access
  operation_count: 18
  slug: algoum-de-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Ticker/CIK resolution and company search, the raw SEC filing behind every record, and the freshness of each data source.
  name: Algoum Common API
  phrasing_intents:
  - id: resolveTickers
    intent: Find a company's CIK from a ticker
    question: How do I find the Central Index Key for a ticker like AAPL?
  - id: getFiling
    intent: Get the raw SEC filing behind a record
    question: Where is the original SEC filing that a record came from?
  - id: getStatus
    intent: Check data freshness per source
    question: When was each data source last imported?
  phrasing_ops: 3
  slug: algoum-de-common-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Material events a company has to disclose – leadership changes, mergers, bankruptcies, cyber incidents and more. Available as searchable history, as a cross-market feed and as a push stream.
  name: Algoum Events API
  phrasing_intents:
  - id: listEvents
    intent: Search material events
    question: What material events has a company filed recently?
  - id: listRecentEvents
    intent: Get recently filed material events
    question: What material events were filed in the last hour?
  - id: getEvent
    intent: Get one material event
    question: What did a specific material event say?
  - id: streamEvents
    intent: Stream new material events
    question: Can I get new material events pushed to me as they come in?
  phrasing_ops: 4
  slug: algoum-de-events-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Buys and sells reported by officers, directors and 10% owners, plus the signals derived from them (cluster buys, buy/sell ratio). Source are the SEC forms 4 and 5, which reach the API within minutes o
  name: Algoum Insider API
  phrasing_intents:
  - id: listInsiderTransactions
    intent: Search insider trades
    question: Which insiders bought or sold a stock over a date range?
  - id: listRecentInsiderTransactions
    intent: See the latest insider trades across all stocks
    question: What's the newest insider trading across the whole market?
  - id: getInsiderTransaction
    intent: Get one insider trade
    question: What does a single insider trade filing contain?
  - id: listClusterBuys
    intent: Find companies with many insiders buying
    question: Which companies have several insiders buying at the same time?
  - id: streamClusterBuys
    intent: Stream new cluster buys as they happen
    question: Can I get real-time alerts when many insiders buy a stock?
  - id: getInsiderConfidence
    intent: Score insider buying vs selling
    question: Are company officers buying or selling more?
  phrasing_ops: 6
  slug: algoum-de-insider-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: Quarterly portfolios of institutional investors and the aggregated picture per stock. 13F filings are due 45 days after quarter end, so the most recent quarter fills up over several weeks.
  name: Algoum Institutional API
  phrasing_intents:
  - id: listFunds
    intent: Search funds and money managers
    question: Which investment funds have a name close to Bridgewater?
  - id: getFundHoldings
    intent: Get a fund's portfolio for a quarter
    question: What does a fund hold in its portfolio for a given quarter?
  - id: listHoldingsByStock
    intent: Find funds holding a stock
    question: Which funds hold a particular stock?
  - id: getInstitutionalSentiment
    intent: Get the aggregated buy/sell picture for a stock
    question: Are funds buying or selling a stock overall?
  - id: listInstitutionalDisclosures
    intent: List recently filed 13F disclosures
    question: Which funds filed 13F holdings most recently?
  phrasing_ops: 5
  slug: algoum-de-institutional-api
- baseURL: https://api.algoum.de/v1
  baseurl_source: declared
  description: 'Disclosures of more than 5% of a US-listed issuer''s voting stock: with the intent to influence the issuer (Schedule 13D) or passively (Schedule 13G), and their amendments. One record per filing, with '
  name: Algoum Ownership API
  phrasing_intents:
  - id: listStakes
    intent: Search Schedule 13D and 13G filings
    question: Who has filed a Schedule 13D or 13G on a company?
  - id: getStake
    intent: Get one Schedule 13D or 13G filing
    question: What does a specific Schedule 13D filing say?
  phrasing_ops: 2
  slug: algoum-de-ownership-api
artifact_total: 28
asyncapis:
- description: ''
  name: Algoum De Webhooks
  slug: algoum-de-webhooks
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://algoum.de/docs/changelog#versioning
- group: commercial
  href: https://artifacts.apis.io/algoum-de/finops/algoum-de-finops.yml
  title: ''
  type: FinOps
  url: finops/algoum-de-finops.yml
- group: build
  href: https://artifacts.apis.io/algoum-de/integrations/algoum-de-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/algoum-de-integration-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://algoum.de/blog
- group: design
  href: https://artifacts.apis.io/algoum-de/asyncapi/algoum-de-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/algoum-de-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/algoum-de/changelog/algoum-de-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/algoum-de-changelog.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/security/algoum-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/algoum-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/well-known/algoum-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algoum-de-security.txt
- group: auth
  href: https://artifacts.apis.io/algoum-de/well-known/algoum-de-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algoum-de-api-security.txt
- group: agent
  href: https://artifacts.apis.io/algoum-de/well-known/algoum-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algoum-de-well-known.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/security/algoum-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/algoum-de-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/algoum-de/agentic-access/algoum-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algoum-de-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/algoum-de/plans/algoum-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algoum-de-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://algoum.de/docs/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://algoum.de/docs/changelog
- group: agent
  href: https://artifacts.apis.io/algoum-de/llms/algoum-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algoum-de-llms.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://algoum.de/.well-known/security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://algoum.de/.well-known/api-catalog
- group: operate
  href: https://artifacts.apis.io/algoum-de/rate-limits/algoum-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/algoum-de-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/rules/algoum-de-rules.yml
  title: ''
  type: Spectral
  url: rules/algoum-de-rules.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/json-ld/algoum-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algoum-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/algoum-de/vocabulary/algoum-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algoum-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/algoum-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/data-model/algoum-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algoum-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/conventions/algoum-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algoum-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/authentication/algoum-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algoum-de-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.algoum.de/v1/status
- group: design
  href: https://artifacts.apis.io/algoum-de/lifecycle/algoum-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algoum-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/errors/algoum-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algoum-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algoum-de/conformance/algoum-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algoum-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algoum-de/mcp/algoum-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algoum-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/algoum-de/hosts/algoum-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algoum-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/algoum-de/security/algoum-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algoum-de-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://algoum.de/docs
- group: start
  title: ''
  type: Console
  url: https://api.algoum.de/v1/docs/
- group: company
  title: ''
  type: Website
  url: https://algoum.de/
- group: docs
  title: ''
  type: APIReference
  url: https://algoum.de/docs
- group: docs
  title: ''
  type: Documentation
  url: https://algoum.de/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://algoum.de/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://algoum.de/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algoum.de/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algoum.de/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://algoum.de/signup
- group: start
  title: ''
  type: Login
  url: https://algoum.de/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fi4all
- group: commercial
  href: https://artifacts.apis.io/algoum-de/terms/algoum-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algoum-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algoum-de/privacy/algoum-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algoum-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algoum-de/eligibility/algoum-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algoum-de-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/algoum-de/data-license/algoum-de-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algoum-de-data-license.yml
created: '2026-10-30'
description: algoum provides a SEC EDGAR API delivering insider trades, 8‑K filings and 13F data in clear, plain‑language JSON. It transforms official company disclosures into easy‑to‑read updates for investors and algorithmic traders, offering free access (currently an open test phase) and no ads; every request needs a free personal API key sent as a bearer token. The service includes real‑time streaming, MCP integration, and comprehensive documentation, aiming to make financial filings transparent and actionable.
finops:
- has_sources: true
  method: derived
  name: Algoum Finops
  primary_unit: requests
  service_category: ''
  slug: algoum-de-finops
  template: false
image: https://algoum.de/favicon.svg
json_schemas:
- name: ClusterBuy
  property_count: 15
  slug: algoum-de-cluster-buy
- name: Disclosure
  property_count: 7
  slug: algoum-de-disclosure
- name: Envelope
  property_count: 1
  slug: algoum-de-envelope
- name: Event
  property_count: 9
  slug: algoum-de-event
- name: Filing
  property_count: 6
  slug: algoum-de-filing
- name: Holding
  property_count: 11
  slug: algoum-de-holding
- name: InsiderTransaction
  property_count: 20
  slug: algoum-de-insider-transaction
- name: InstitutionalSentiment
  property_count: 11
  slug: algoum-de-institutional-sentiment
- name: SourceStatus
  property_count: 5
  slug: algoum-de-source-status
- name: Stake
  property_count: 24
  slug: algoum-de-stake
- name: TickerEntry
  property_count: 3
  slug: algoum-de-ticker-entry
jsonld:
- class_count: 19
  name: Algoum De Context
  property_count: 71
  slug: algoum-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.algoum.de requiring an API key.
  name: Algoum MCP Server
  slug: algoum-de-mcp-yml
modified: '2026-12-02'
name: Algoum
nav: Providers
network: true
overview: 'Algoum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Common API, Events API, Insider API, and 2 more. Tagged areas include Company, Finance, SEC, Insider Trading, and Institutional Holdings.


  The Algoum catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Algoum''s developer surface includes engineering blog, changelog, pricing, authentication, developer console, API reference, documentation, and 42 more developer resources.'
plans:
- name: Algoum Plans Pricing
  plan_count: 1
  slug: algoum-de-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Algoum Rate Limits
  slug: algoum-de-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Algoum API Rules
  rule_count: 21
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 4
  slug: algoum-de-rules
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 20.6
      score: 33.5
      weight: 0.15
    base: 69.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.63
  coverage:
    artifact_dirs: 48
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 85.2
    developer_ergonomics: 69.1
    discoverability: 85.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/algoum-de/algoum-de-2026-11-03T120620.png
security:
- kind: authentication
  name: Algoum Authentication
  slug: algoum-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Algoum Domain Security
  slug: algoum-de-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Algoum Vulnerability Disclosure
  slug: algoum-de-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-recent-insider-transactions
  slug: algoum-de-get-recent-insider-transactions
  url: https://artifacts.apis.io/algoum-de/skills/algoum-de-get-recent-insider-transactions.md
slug: algoum-de
tags:
- Company
- Finance
- SEC
- Insider Trading
- Institutional Holdings
- Material Events
- Beneficial Ownership
website: https://algoum.de/
---
