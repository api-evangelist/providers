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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nordic Financial News Agentic Access
  operation_count: 30
  slug: nordic-financial-news-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing 19 read tools over the same data as the REST API, with OAuth 2.1 or static Bearer API keys.
  name: Nordic Financial News MCP Server
  slug: nordic-financial-news-mcp
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Articles API from Nordic Financial News — 2 operation(s) for articles.
  name: Nordic Financial News Articles API
  phrasing_intents:
  - id: getApiV1ArticlesById
    intent: Get a financial news article
    question: Can I read the headline, summary and key points of one Nordic financial news article?
  - id: getApiV1Articles
    intent: List financial news articles
    question: Which Nordic financial news articles cover a particular company ticker?
  phrasing_ops: 2
  slug: nordic-financial-news-articles-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Calendar Events API from Nordic Financial News — 2 operation(s) for calendar events.
  name: Nordic Financial News Calendar Events API
  phrasing_intents:
  - id: getApiV1CalendarEvents
    intent: List scheduled Nordic financial calendar events
    question: When are the next earnings calls and AGMs for Nordic companies?
  - id: getApiV1CalendarEventsById
    intent: Get a scheduled calendar event
    question: What are the details of one scheduled earnings call?
  phrasing_ops: 2
  slug: nordic-financial-news-calendar-events-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Categories API from Nordic Financial News — 1 operation(s) for categories.
  name: Nordic Financial News Categories API
  phrasing_intents:
  - id: getApiV1Categories
    intent: List enabled news categories
    question: Which categories can I filter Nordic financial news articles by?
  phrasing_ops: 1
  slug: nordic-financial-news-categories-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Companies API from Nordic Financial News — 6 operation(s) for companies.
  name: Nordic Financial News Companies API
  phrasing_intents:
  - id: getApiV1Companies
    intent: List Nordic companies covered in financial news
    question: Which Nordic companies are covered in financial news?
  - id: getApiV1CompaniesByIdentifier
    intent: Get a company's details
    question: What is the description and sector of a company?
  - id: getApiV1CompaniesByIdentifierArticles
    intent: List articles mentioning a company
    question: What news articles have been published about a company?
  - id: getApiV1CompaniesByIdentifierStories
    intent: List stories mentioning a company
    question: What stories have been written about a company?
  - id: getApiV1CompaniesByIdentifierEvents
    intent: List events a company participates in
    question: Which events has a company participated in?
  - id: getApiV1CompaniesByIdentifierCalendarEvents
    intent: List a company's upcoming calendar events
    question: When are a company's next earnings reports and AGMs?
  phrasing_ops: 6
  slug: nordic-financial-news-companies-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Countries API from Nordic Financial News — 2 operation(s) for countries.
  name: Nordic Financial News Countries API
  phrasing_intents:
  - id: getApiV1Countries
    intent: List Nordic countries
    question: Which Nordic countries does the financial news API cover?
  - id: getApiV1CountriesByIdentifier
    intent: Get a Nordic country's details
    question: What stock exchanges are in a given Nordic country?
  phrasing_ops: 2
  slug: nordic-financial-news-countries-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Event Types API from Nordic Financial News — 1 operation(s) for event types.
  name: Nordic Financial News Event Types API
  phrasing_intents:
  - id: getApiV1EventTypes
    intent: List economic event types
    question: What event types can I filter news events by?
  phrasing_ops: 1
  slug: nordic-financial-news-event-types-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Events API from Nordic Financial News — 2 operation(s) for events.
  name: Nordic Financial News Events API
  phrasing_intents:
  - id: getApiV1Events
    intent: List financial events
    question: What earnings reports, M&A deals and executive changes have been reported in the Nordics this week?
  - id: getApiV1EventsById
    intent: Get a financial event
    question: What does a single financial event contain?
  phrasing_ops: 2
  slug: nordic-financial-news-events-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Exchanges API from Nordic Financial News — 3 operation(s) for exchanges.
  name: Nordic Financial News Exchanges API
  phrasing_intents:
  - id: getApiV1Exchanges
    intent: List Nordic stock exchanges
    question: Which stock exchanges are active in the Nordic region?
  - id: getApiV1ExchangesByIdentifier
    intent: Get details of one stock exchange
    question: What currency and timezone does a particular Nordic exchange use?
  - id: getApiV1ExchangesByIdentifierCompanies
    intent: List companies listed on an exchange
    question: Which companies trade on a given Nordic exchange?
  phrasing_ops: 3
  slug: nordic-financial-news-exchanges-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Nordic Financial News — 1 operation(s) for health.
  name: Nordic Financial News Health API
  phrasing_intents:
  - id: getApiV1Health
    intent: Check the API health status
    question: Is the Nordic Financial News API up and responding?
  phrasing_ops: 1
  slug: nordic-financial-news-health-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Indices API from Nordic Financial News — 3 operation(s) for indices.
  name: Nordic Financial News Indices API
  phrasing_intents:
  - id: getApiV1Indices
    intent: List Nordic stock indices
    question: Which Nordic stock indices are available, like the OMXS30 or CRIX?
  - id: getApiV1IndicesByIdentifier
    intent: Get details of one index
    question: What companies are in the OMXS30, and what does its description say?
  - id: getApiV1IndicesByIdentifierCompanies
    intent: List companies in an index
    question: Which companies are members of the CRIX index?
  phrasing_ops: 3
  slug: nordic-financial-news-indices-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Meta API from Nordic Financial News — 1 operation(s) for meta.
  name: Nordic Financial News Meta API
  phrasing_intents:
  - id: getApiV1Meta
    intent: Get API metadata
    question: Which API version and rate limits does the Nordic Financial News API use?
  phrasing_ops: 1
  slug: nordic-financial-news-meta-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Search API from Nordic Financial News — 1 operation(s) for search.
  name: Nordic Financial News Search API
  phrasing_intents:
  - id: getApiV1Search
    intent: Search news articles and related entities
    question: Can I search Nordic financial news by keyword?
  phrasing_ops: 1
  slug: nordic-financial-news-search-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Sources API from Nordic Financial News — 1 operation(s) for sources.
  name: Nordic Financial News Sources API
  phrasing_intents:
  - id: getApiV1Sources
    intent: List enabled news sources
    question: Which news sources does Nordic Financial News cover?
  phrasing_ops: 1
  slug: nordic-financial-news-sources-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Stories API from Nordic Financial News — 2 operation(s) for stories.
  name: Nordic Financial News Stories API
  phrasing_intents:
  - id: getApiV1Stories
    intent: List published financial stories
    question: What happened in the Nordic markets today?
  - id: getApiV1StoriesById
    intent: Get a story's full details
    question: What does a single story contain?
  phrasing_ops: 2
  slug: nordic-financial-news-stories-api
- baseURL: https://nordicfinancialnews.com/api/v1
  baseurl_source: declared
  description: The Watchlists API from Nordic Financial News — 2 operation(s) for watchlists.
  name: Nordic Financial News Watchlists API
  phrasing_intents:
  - id: getApiV1Watchlists
    intent: List my watchlists
    question: Which watchlists do I have saved?
  - id: getApiV1WatchlistsById
    intent: Get the companies in a watchlist
    question: Which companies are in a particular watchlist?
  phrasing_ops: 2
  slug: nordic-financial-news-watchlists-api
artifact_total: 48
common:
- group: commercial
  href: https://artifacts.apis.io/nordic-financial-news/finops/nordic-financial-news-finops.yml
  title: ''
  type: FinOps
  url: finops/nordic-financial-news-finops.yml
- group: auth
  href: https://artifacts.apis.io/nordic-financial-news/security/nordic-financial-news-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nordic-financial-news-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nordic-financial-news/well-known/nordic-financial-news-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordic-financial-news-security.txt
- group: build
  href: https://artifacts.apis.io/nordic-financial-news/integrations/nordic-financial-news-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nordic-financial-news-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/nordic-financial-news/security/nordic-financial-news-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nordic-financial-news-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/capabilities/nordic-financial-news-capability-edges.yml
  title: Nordic Financial News Business Capability Map
  type: CapabilityMap
  url: capabilities/nordic-financial-news-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nordic-financial-news/agentic-access/nordic-financial-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nordic-financial-news-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nordic-financial-news/rate-limits/nordic-financial-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nordic-financial-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nordic-financial-news/plans/nordic-financial-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nordic-financial-news-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/rules/nordic-financial-news-rules.yml
  title: ''
  type: Spectral
  url: rules/nordic-financial-news-rules.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/json-ld/nordic-financial-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nordic-financial-news-context.jsonld
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/vocabulary/nordic-financial-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nordic-financial-news-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/data-model/nordic-financial-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nordic-financial-news-data-model.yml
- group: build
  href: https://artifacts.apis.io/nordic-financial-news/cli/nordic-financial-news-cli.yml
  title: ''
  type: CLI
  url: cli/nordic-financial-news-cli.yml
- group: operate
  href: https://artifacts.apis.io/nordic-financial-news/changelog/nordic-financial-news-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nordic-financial-news-changelog.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/conventions/nordic-financial-news-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nordic-financial-news-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nordic-financial-news/scopes/nordic-financial-news-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nordic-financial-news-scopes.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/lifecycle/nordic-financial-news-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nordic-financial-news-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/errors/nordic-financial-news-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nordic-financial-news-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nordic-financial-news/conformance/nordic-financial-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nordic-financial-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nordic-financial-news/llms/nordic-financial-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nordic-financial-news-llms.txt
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/a2a/nordic-financial-news-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nordic-financial-news-a2a.yml
- group: build
  href: https://artifacts.apis.io/nordic-financial-news/mcp/nordic-financial-news-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nordic-financial-news-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nordic-financial-news/mcp/nordic-financial-news-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nordic-financial-news-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nordic-financial-news/well-known/nordic-financial-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nordic-financial-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/hosts/nordic-financial-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordic-financial-news-hosts.yml
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/vendors/nordic-financial-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nordic-financial-news-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nordicfinancialnews.com/news
- group: auth
  href: https://artifacts.apis.io/nordic-financial-news/authentication/nordic-financial-news-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nordic-financial-news-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nordic-financial-news/security/nordic-financial-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordic-financial-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nordicfinancialnews.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nordicfinancialnews.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nordicfinancialnews.com/
- group: start
  title: Interactive API playground (every endpoint in the API reference)
  type: Console
  url: https://docs.nordicfinancialnews.com/api-reference/introduction
- group: build
  title: Calendar events examples
  type: Examples
  url: https://docs.nordicfinancialnews.com/api-examples/calendar-events
- group: build
  title: Company news examples
  type: Examples
  url: https://docs.nordicfinancialnews.com/api-examples/company-news
- group: agent
  href: https://artifacts.apis.io/nordic-financial-news/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/well-known/nordic-financial-news-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/nordic-financial-news-api-catalog.json
- group: agent
  title: llms.txt (docs host)
  type: LLMsTxt
  url: https://docs.nordicfinancialnews.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nordicfinancialnews.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nordicfinancialnews.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://nordicfinancialnews.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nordicfinancialnews.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://nordicfinancialnews.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nordicfinancialnews.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nordicfinancialnews.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nordic-financial-news
- group: company
  title: ''
  type: Blog
  url: https://nordicfinancialnews.com/blog
- group: operate
  title: ''
  type: Support
  url: https://nordicfinancialnews.com/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nordicfinancialnews.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nordicfinancialnews.com/
- group: other
  title: ''
  type: X
  url: https://x.com/nordicfinnews
- group: commercial
  href: https://artifacts.apis.io/nordic-financial-news/terms/nordic-financial-news-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nordic-financial-news-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/privacy/nordic-financial-news-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nordic-financial-news-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nordic-financial-news/eligibility/nordic-financial-news-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nordic-financial-news-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nordic-financial-news/ai-preferences/nordic-financial-news-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nordic-financial-news-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nordic-financial-news/data-license/nordic-financial-news-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nordic-financial-news-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nordic-financial-news/nfn-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.nordicfinancialnews.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.nordicfinancialnews.com/.well-known/skills/index.json
created: '2026-10-09'
description: Nordic Financial News delivers structured, English-translated financial news from 70+ Nordic-language sources across Sweden, Norway, Denmark, Finland and Iceland, with synthesized stories, company and exchange reference data, and a financial calendar of earnings, dividends and AGMs, through a REST API, a remote OAuth MCP server and the nfn CLI.
finops:
- has_sources: true
  method: derived
  name: Nordic Financial News Finops
  primary_unit: subscription
  service_category: ''
  slug: nordic-financial-news-finops
  template: false
image: https://nordicfinancialnews.com/assets/nfn-og-c4be56ba.jpg
json_schemas:
- name: ArticleDetail
  property_count: 16
  slug: nordic-financial-news-article-detail
- name: ArticleSummary
  property_count: 11
  slug: nordic-financial-news-article-summary
- name: CalendarEventSummary
  property_count: 18
  slug: nordic-financial-news-calendar-event-summary
- name: CategorySummary
  property_count: 2
  slug: nordic-financial-news-category-summary
- name: CompanyDetail
  property_count: 20
  slug: nordic-financial-news-company-detail
- name: CompanySummary
  property_count: 8
  slug: nordic-financial-news-company-summary
- name: CountrySummary
  property_count: 3
  slug: nordic-financial-news-country-summary
- name: EventDetail
  property_count: 19
  slug: nordic-financial-news-event-detail
- name: EventSummary
  property_count: 13
  slug: nordic-financial-news-event-summary
- name: EventTypeSummary
  property_count: 5
  slug: nordic-financial-news-event-type-summary
- name: ExchangeDetail
  property_count: 11
  slug: nordic-financial-news-exchange-detail
- name: ExchangeSummary
  property_count: 5
  slug: nordic-financial-news-exchange-summary
- name: IndexDetail
  property_count: 7
  slug: nordic-financial-news-index-detail
- name: IndexSummary
  property_count: 5
  slug: nordic-financial-news-index-summary
- name: SourceSummary
  property_count: 5
  slug: nordic-financial-news-source-summary
- name: StoryDetail
  property_count: 13
  slug: nordic-financial-news-story-detail
- name: StorySummary
  property_count: 11
  slug: nordic-financial-news-story-summary
- name: WatchlistSummary
  property_count: 6
  slug: nordic-financial-news-watchlist-summary
jsonld:
- class_count: 14
  name: Nordic Financial News Context
  property_count: 56
  slug: nordic-financial-news-context
layout: provider
mcp_servers:
- description: Remote MCP server at nordicfinancialnews.com requiring OAuth; 19 tools listed.
  name: Nordic Financial News MCP server
  slug: nordic-financial-news-mcp-server
modified: '2026-10-09'
name: Nordic Financial News
nav: Providers
network: true
overview: 'Nordic Financial News publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Articles API, Calendar Events API, Categories API, and 13 more. Tagged areas include Company, Financial News, Nordic, Market Data, and Financial Calendar.


  The Nordic Financial News catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nordic Financial News'' developer surface includes CLI, changelog, authentication, documentation, developer console, code examples, API reference, and 53 more developer resources.'
plans:
- name: Nordic Financial News Plans Pricing
  plan_count: 3
  slug: nordic-financial-news-plans-pricing
- name: Nordic Financial News Price Estimates
  plan_count: 0
  slug: nordic-financial-news-price-estimates
random_paper: 27
rate_limits:
- limit_count: 3
  name: Nordic Financial News Rate Limits
  slug: nordic-financial-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Nordic Financial News API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 9
  slug: nordic-financial-news-rules
scopes:
- name: Nordic Financial News Scopes
  scope_count: 2
  slug: nordic-financial-news-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 76.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 20.6
      score: 43.3
      weight: 0.15
    base: 72.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.27
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 78.4
    discoverability: 86.7
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 76.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nordic-financial-news/nordic-financial-news-2026-10-11T111624.png
security:
- kind: authentication
  name: Nordic Financial News Authentication
  slug: nordic-financial-news-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nordic Financial News Domain Security
  slug: nordic-financial-news-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nordic Financial News Vulnerability Disclosure
  slug: nordic-financial-news-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: nfn-cli
  slug: nordic-financial-news-nfn-cli-skill
  url: https://artifacts.apis.io/nordic-financial-news/skills/nordic-financial-news-nfn-cli-skill.md
- name: NFN
  slug: nordic-financial-news-nfn-skill
  url: https://artifacts.apis.io/nordic-financial-news/skills/nordic-financial-news-nfn-skill.md
slug: nordic-financial-news
tags:
- Company
- Financial News
- Nordic
- Market Data
- Financial Calendar
- MCP
- News API
website: https://nordicfinancialnews.com/
---
