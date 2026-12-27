---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Factiva Agentic Access
  operation_count: 22
  slug: factiva-agentic-access
  summary_line: 22 operations · 1 acting
api_count: 3
apis:
- description: Provides programmatic access to create, retrieve, and manage news snapshots based on search queries and filters. Supports analytics explain jobs and time series operations for volume estimation and tr
  name: Factiva Snapshots API
  slug: factiva-snapshots-api
- description: Real-time streaming API that delivers continuous feeds of news content matching specified criteria and filters. Supports creating and managing stream subscriptions with listener methods for pushing co
  name: Factiva Streams API
  slug: factiva-streams-api
- description: 'Enables large-scale extraction of historical news articles and content based on complex queries and date ranges. After job validation, a Snapshot ID is provided along with a list of files to download '
  name: Factiva Extractions API
  slug: factiva-extractions-api
- description: Provides access to aggregated analytics, trends, and insights derived from Factiva's news and content database. Supports volume estimation, explain jobs, and time series analysis for understanding new
  name: Factiva Analytics API
  slug: factiva-analytics-api
- description: Explores the taxonomy of the Factiva databases using Dow Jones Intelligent Identifiers (DJID). Provides access to approximately 350,000 taxonomy codes covering industries, regions, news subjects, comp
  name: Factiva DJID Taxonomy API
  slug: factiva-djid-taxonomy-api
- description: Enables retrieval of codes necessary to search for companies, currencies, exchanges, locations, industries, instruments, and news subjects within Factiva. Each data item is identified by a unique Fact
  name: Factiva Code API
  slug: factiva-code-api
- description: Provides retrieval functionality that returns licensed news articles as part of trusted data sources in a retrieval-augmented generation (RAG) stack. Designed for enterprise customers building chatbot
  name: Factiva Retrieval API
  slug: factiva-retrieval-api
- description: Retrieves real-time quotes, delayed quotes, and time series market data for US, Canadian, and global companies. Supports lookups by Dow Jones Ticker, Factiva Code, CUSIP, DUNS, or ISIN to retrieve mar
  name: Factiva Market Data API
  slug: factiva-market-data-api
- baseURL: https://api.dowjones.com/factiva/snapshots/v1
  baseurl_source: declared
  description: The Content API from Factiva — 15 operation(s) for content.
  name: Factiva Content API
  phrasing_intents:
  - id: getAlertsById
    intent: Get an alert by id
    question: How do I fetch a single alert by its id?
  - id: getRefsByRef
    intent: Get an article by its content reference
    question: How do I fetch a news article from its content reference?
  - id: getRefs
    intent: Get articles by content reference
    question: How do I fetch several articles from a list of content references?
  - id: getRefsByRefRedirect
    intent: Get an article by reference and follow its redirect
    question: How do I resolve a content reference to its article URL?
  - id: getRefsByRefBinary
    intent: Get the binary of an article by reference
    question: How do I download the full image or PDF of an article?
  - id: Collection_Get
    intent: Get a newsletter edition by ID
    question: How do I fetch a specific newsletter edition in the Newsplus content API?
  - id: getNewsplusCollectionsByCode
    intent: Find a Newsplus collection by code
    question: Can I look up a Newsplus collection by its code?
  - id: Search_Get
    intent: Search articles with a GET request
    question: How do I search articles with a simple GET search string?
  phrasing_ops: 16
  slug: factiva-content-api
- baseURL: https://api.dowjones.com/factiva/snapshots/v1
  baseurl_source: declared
  description: The Content Search API from Factiva — 1 operation(s) for content search.
  name: Factiva Content Search API
  phrasing_intents:
  - id: postContentRealtimeSearch
    intent: Search the realtime content index
    question: How do I search the realtime content index for a term?
  phrasing_ops: 1
  slug: factiva-content-search-api
- baseURL: https://api.dowjones.com/factiva/snapshots/v1
  baseurl_source: declared
  description: Default section
  name: Factiva Default API
  phrasing_intents:
  - id: getSwagger
    intent: Get the API Swagger document
    question: Where is the OpenAPI spec for the Factiva search API?
  phrasing_ops: 1
  slug: factiva-default-api
- baseURL: https://api.dowjones.com/factiva/snapshots/v1
  baseurl_source: declared
  description: The Editions API from Factiva — 2 operation(s) for editions.
  name: Factiva Editions API
  phrasing_intents:
  - id: EditionsRead
    intent: List a newsletter's editions
    question: What editions has a newsletter been published in?
  - id: EditionReadById
    intent: Get one newsletter edition
    question: How do I read a single edition of a newsletter?
  phrasing_ops: 2
  slug: factiva-editions-api
- baseURL: https://api.dowjones.com/factiva/snapshots/v1
  baseurl_source: declared
  description: The Newsletters API from Factiva — 2 operation(s) for newsletters.
  name: Factiva Newsletters API
  phrasing_intents:
  - id: NewslettersRead
    intent: List newsletters
    question: Which newsletters are available to me?
  - id: NewsletterReadById
    intent: Get a newsletter by ID
    question: How do I read one newsletter by its ID?
  phrasing_ops: 2
  slug: factiva-newsletters-api
artifact_total: 27
asyncapis:
- description: ''
  name: Factiva Streams Events
  slug: factiva-streams-events
common:
- group: other
  href: https://artifacts.apis.io/factiva/overlays/factiva-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/factiva-content-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/factiva/skills/factiva-search-and-fetch-article.md
  title: ''
  type: AgentSkill
  url: skills/factiva-search-and-fetch-article.md
- group: other
  href: https://artifacts.apis.io/factiva/overlays/factiva-newsletters-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/factiva-newsletters-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/factiva/skills/factiva-read-newsletter-editions.md
  title: ''
  type: AgentSkill
  url: skills/factiva-read-newsletter-editions.md
- group: other
  href: https://artifacts.apis.io/factiva/overlays/factiva-company-news-radar-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/factiva-company-news-radar-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/factiva/skills/factiva-company-news-radar.md
  title: ''
  type: AgentSkill
  url: skills/factiva-company-news-radar.md
- group: agent
  href: https://artifacts.apis.io/factiva/agentic-access/factiva-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factiva-agentic-access.yml
- group: auth
  title: ''
  type: Authentication
  url: https://developer.dowjones.com/documents/factiva_integration-essentials-authentication
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dowjones/developer-platform-archived/issues
- group: auth
  href: https://artifacts.apis.io/factiva/security/factiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factiva-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.postman.com/dj-cse/dow-jones-apis/collection/l9tpql6/factiva-apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.postman.com/dj-cse/dow-jones-apis/documentation/l9tpql6/factiva-apis
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/dj-cse/dow-jones-apis/documentation/l9tpql6/factiva-apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dowjones.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dowjones.com/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://developer.dowjones.com/support
- group: company
  title: ''
  type: Website
  url: https://www.dowjones.com/business-intelligence/factiva/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/dowjones
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/dowjones
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dowjones
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dowjones/developer-platform-archived
- group: build
  href: https://artifacts.apis.io/factiva/packages/factiva-packages.yml
  title: ''
  type: SDKs
  url: packages/factiva-packages.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dow-jones
- group: other
  title: ''
  type: X
  url: https://twitter.com/DowJones
- group: start
  title: ''
  type: SignUp
  url: https://developer.dowjones.com/request-trial
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dowjones.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.postman.com/dj-cse/dow-jones-apis/documentation/l9tpql6/factiva-apis
- group: start
  title: ''
  type: Quickstart
  url: https://developer.dowjones.com/documents/site-docs-getting_started-quick_start-getting_credentials
- group: build
  href: https://artifacts.apis.io/factiva/packages/factiva-packages.yml
  title: ''
  type: Packages
  url: packages/factiva-packages.yml
- group: agent
  href: https://artifacts.apis.io/factiva/well-known/factiva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factiva-well-known.yml
- group: auth
  href: https://artifacts.apis.io/factiva/scopes/factiva-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/factiva-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://accounts.dowjones.com/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/factiva/conventions/factiva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/factiva-conventions.yml
- group: design
  href: https://artifacts.apis.io/factiva/lifecycle/factiva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/factiva-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.dowjones.com/documents/factiva_integration-essentials-deprecation_and_sunset-policy
- group: design
  title: ''
  type: Versioning
  url: https://developer.dowjones.com/documents/factiva_integration-essentials-versioning
- group: operate
  href: https://artifacts.apis.io/factiva/changelog/factiva-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/factiva-changelog.yml
- group: design
  href: https://artifacts.apis.io/factiva/errors/factiva-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factiva-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factiva/errors/factiva-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/factiva-error-codes.yml
- group: design
  href: https://artifacts.apis.io/factiva/conformance/factiva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factiva-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dowjones.com/iso-certification/
- group: auth
  href: https://artifacts.apis.io/factiva/security/factiva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/factiva-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dowjones.com/security/
- group: design
  href: https://artifacts.apis.io/factiva/data-model/factiva-data-model.yml
  title: ''
  type: DataModel
  url: data-model/factiva-data-model.yml
- group: agent
  href: https://artifacts.apis.io/factiva/llms/factiva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factiva-llms.txt
- group: agent
  href: https://artifacts.apis.io/factiva/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/factiva/asyncapi/factiva-streams-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/factiva-streams-events.yml
- group: commercial
  href: https://artifacts.apis.io/factiva/plans/factiva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factiva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/factiva/rate-limits/factiva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factiva-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/factiva/finops/factiva-finops.yml
  title: ''
  type: FinOps
  url: finops/factiva-finops.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/dow-jones-apis/documentation/l9tpql6/factiva-apis
- group: operate
  href: https://artifacts.apis.io/factiva/deprecation/factiva-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/factiva-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/factiva/compliance/factiva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/factiva-compliance.yml
created: '2024'
description: 'Factiva is Dow Jones'' business information and research service, providing licensed access to a global news and data archive drawn from more than 33,000 sources across 200 countries and 28 languages. Its API suite lets organizations search and retrieve licensed articles, run one-time historical extractions (Snapshots), subscribe to real-time filtered news streams over Google Cloud Pub/Sub, resolve the ~350,000-code Dow Jones Intelligent Identifiers taxonomy of companies, industries, regions and news subjects, and feed copyright-compliant content into retrieval-augmented generation stacks. Access is contract-based: there is no self-service signup and no published pricing, and credentials are issued by Dow Jones after a trial request.'
finops:
- has_sources: true
  method: derived
  name: Factiva Finops
  primary_unit: ''
  service_category: ''
  slug: factiva-finops
  template: true
image: https://www.dowjones.com/wp-content/uploads/sites/9/2021/03/factiva-logo.png
layout: provider
modified: '2026-08-13'
name: Factiva
nav: Providers
network: true
overview: 'Factiva publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Snapshots API, Streams API, Extractions API, and 10 more. Tagged areas include Artificial Intelligence, Business Intelligence, Content Aggregation, Enterprise Data, and Generative AI.


  The Factiva catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Factiva''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, signup flow, API reference, and 46 more developer resources.'
plans:
- name: Factiva Plans Pricing
  plan_count: 0
  slug: factiva-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Factiva Rate Limits
  slug: factiva-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Factiva API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 8
  slug: factiva-rules
scopes:
- name: Factiva Scopes
  scope_count: 8
  slug: factiva-scopes
  summary_line: 8 scopes · password/authorizationCode/implicit
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 20.6
      score: 44.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.2
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 66.9
    discoverability: 71.4
    operational_transparency: 47.6
  previous_composite: 53.2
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 44.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/factiva/factiva-2026-06-20T181007.png
security:
- kind: authentication
  name: Factiva Authentication
  slug: factiva-authentication
  summary_line: apiKey/http/oauth2 · 2 schemes
- kind: domain-security
  name: Factiva Domain Security
  slug: factiva-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Factiva Vulnerability Disclosure
  slug: factiva-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Factiva Trust Center
  slug: factiva-trust-center
  summary_line: ISO/IEC 27001, ISAE 3000
skill_count: 3
skills:
- name: Run a Factiva company news radar screen
  slug: factiva-company-news-radar
  url: https://artifacts.apis.io/factiva/skills/factiva-company-news-radar.md
- name: Read Factiva newsletters and their editions
  slug: factiva-read-newsletter-editions
  url: https://artifacts.apis.io/factiva/skills/factiva-read-newsletter-editions.md
- name: Search Factiva and fetch a licensed article
  slug: factiva-search-and-fetch-article
  url: https://artifacts.apis.io/factiva/skills/factiva-search-and-fetch-article.md
slug: factiva
tags:
- Artificial Intelligence
- Business Intelligence
- Content Aggregation
- Enterprise Data
- Generative AI
- Market Data
- Media Monitoring
- News
- News API
- Research
- Taxonomy
website: https://www.dowjones.com/business-intelligence/factiva/
---
