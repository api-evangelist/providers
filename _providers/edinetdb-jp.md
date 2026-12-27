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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: edinetdb-jp Agentic Access
  operation_count: 73
  slug: edinetdb-jp-agentic-access
  summary_line: 73 operations · 2 acting
api_count: 1
apis:
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Companies API from edinetdb-jp — 24 operation(s) for companies.
  name: edinetdb-jp Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List listed companies
    question: Which listed companies in Japan have filed securities reports?
  - id: getCompaniesByCode
    intent: Get a company's profile
    question: What is the basic profile of a listed company?
  - id: getCompaniesByCodeAnalysis
    intent: Get a company's ESG and AI analysis score
    question: What is the ESG and AI analysis score for a company?
  - id: getCompaniesByCodeAuditFees
    intent: Get a company's auditor fees
    question: How much did a company pay its auditor?
  - id: getCompaniesByCodeBuybackPrograms
    intent: Get a company's share buyback programs
    question: What share buyback programs has a company announced?
  - id: getCompaniesByCodeChanges
    intent: Get a company's attribute change history
    question: Has a company's representative, capital or address changed?
  - id: getCompaniesByCodeCompensationText
    intent: Get a company's executive pay text
    question: What does a company's executive pay section say?
  - id: getCompaniesByCodeDirectorCompensation
    intent: Get a company's executive pay breakdown
    question: How much do a company's executives earn broken down by category?
  phrasing_ops: 24
  slug: edinetdb-jp-companies-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Corp API from edinetdb-jp — 2 operation(s) for corp.
  name: edinetdb-jp Corp API
  phrasing_intents:
  - id: getCorp
    intent: Search all Japanese companies
    question: How do I find Japanese companies by name, prefecture or industry?
  - id: getCorpByCorporateNumber
    intent: Get a company's registration profile
    question: What registration details can I get for a company by its corporate number?
  phrasing_ops: 2
  slug: edinetdb-jp-corp-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Corporate Graph API from edinetdb-jp — 2 operation(s) for corporate graph.
  name: edinetdb-jp Corporate Graph API
  phrasing_intents:
  - id: getCompaniesByCodeAppearances
    intent: See how a company is mentioned in other filings
    question: Which companies mention a given firm in their EDINET filings?
  - id: getMainCustomersSearch
    intent: Find listed companies that name a customer
    question: Which listed companies name a particular customer in their filings?
  phrasing_ops: 2
  slug: edinetdb-jp-corporate-graph-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Earnings API from edinetdb-jp — 2 operation(s) for earnings.
  name: edinetdb-jp Earnings API
  phrasing_intents:
  - id: getCalendar
    intent: Get earnings announcement dates
    question: When will listed Japanese companies report their earnings this quarter?
  - id: getCompaniesByCodeEarnings
    intent: Get a company's earnings press releases
    question: What did a company report for its latest earnings, including forecasts?
  phrasing_ops: 2
  slug: edinetdb-jp-earnings-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Events API from edinetdb-jp — 1 operation(s) for events.
  name: edinetdb-jp Events API
  phrasing_intents:
  - id: getEvents
    intent: Get corporate events
    question: What did companies announce about earnings, dividends or M&A today?
  phrasing_ops: 1
  slug: edinetdb-jp-events-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Governance API from edinetdb-jp — 1 operation(s) for governance.
  name: edinetdb-jp Governance API
  phrasing_intents:
  - id: getCompaniesByCodeDirectors
    intent: List a company's directors
    question: Who are the directors of a company according to its securities reports?
  phrasing_ops: 1
  slug: edinetdb-jp-governance-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Industries API from edinetdb-jp — 2 operation(s) for industries.
  name: edinetdb-jp Industries API
  phrasing_intents:
  - id: getIndustries
    intent: List industries
    question: What industries are available for financial data?
  - id: getIndustriesBySlug
    intent: List companies in an industry
    question: Which companies are in a given industry?
  phrasing_ops: 2
  slug: edinetdb-jp-industries-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The IR KPIs API from edinetdb-jp — 2 operation(s) for ir kpis.
  name: edinetdb-jp IR KPIs API
  phrasing_intents:
  - id: getCompaniesByCodeIrKpis
    intent: Get a company's IR KPIs (preview)
    question: What does a company's midterm plan and integrated report say about its financial and ESG targets?
  - id: getIrKpisSearch
    intent: Search IR KPIs across reports
    question: Which companies target a certain ESG goal in a given year?
  phrasing_ops: 2
  slug: edinetdb-jp-ir-kpis-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The IR PDF Distribution API from edinetdb-jp — 5 operation(s) for ir pdf distribution.
  name: edinetdb-jp IR PDF Distribution API
  phrasing_intents:
  - id: getCompaniesByCodeIrDocuments
    intent: List a company's IR PDFs
    question: What IR documents has a company published, like integrated reports and decks?
  - id: getDisclosuresSearch
    intent: Search similar disclosures
    question: How do I find disclosures similar to one I already have?
  - id: getIrDocumentTypes
    intent: List IR document types
    question: Which document types can I search for, like integrated reports and decks?
  - id: getIrDocuments
    intent: Search IR PDFs across companies
    question: How do I find integrated reports across all companies?
  - id: getIrDocumentsByDocIdPdfUrl
    intent: Get a company's original IR PDF URL
    question: Where can I download the original PDF a company posted on its IR site?
  phrasing_ops: 5
  slug: edinetdb-jp-ir-pdf-distribution-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The IR Sections API from edinetdb-jp — 3 operation(s) for ir sections.
  name: edinetdb-jp IR Sections API
  phrasing_intents:
  - id: getCompaniesByCodeIrSections
    intent: Extract IR sections from a company's latest reports
    question: How do I get the latest investor relations sections from one company's PDFs?
  - id: getIrSectionsQaSearch
    intent: Search Q&A sections across IR documents
    question: Can I search Q&A sections in investor relations documents by keyword?
  - id: getIrSectionsSearch
    intent: Search structured IR sections across reports
    question: How do I search investor relations sections by keyword across many companies?
  phrasing_ops: 3
  slug: edinetdb-jp-ir-sections-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Queries API from edinetdb-jp — 5 operation(s) for queries.
  name: edinetdb-jp Queries API
  phrasing_intents:
  - id: getQueriesFinancialTrajectory
    intent: Get a company's 5-year financial trajectory
    question: How has a company's revenue and operating income trended over the last five years?
  - id: getQueriesGovernanceScore
    intent: Get a company's disclosure and diversity score
    question: How diverse is a company's board and leadership pipeline?
  - id: getQueriesMaTargets
    intent: 'Deprecated: Screen stocks for MA targets'
    question: Is the deprecated MA targets screener still available?
  - id: getQueriesPeerComparison
    intent: Benchmark a company against industry peers
    question: How does a company compare to its industry peers on a given metric?
  - id: getQueriesRedFlags
    intent: Get rule-based red flags for a company
    question: Are there any red flags in a company's financial data?
  phrasing_ops: 5
  slug: edinetdb-jp-queries-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Rankings API from edinetdb-jp — 2 operation(s) for rankings.
  name: edinetdb-jp Rankings API
  phrasing_intents:
  - id: getIndustryBenchmarks
    intent: Get industry financial benchmarks
    question: What are the average ROA and ROE for each Japanese industry?
  - id: getRankingsByMetric
    intent: Rank companies by a financial metric
    question: Which companies rank highest on ROE?
  phrasing_ops: 2
  slug: edinetdb-jp-rankings-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Real Estate API from edinetdb-jp — 2 operation(s) for real estate.
  name: edinetdb-jp Real Estate API
  phrasing_intents:
  - id: getCompaniesByCodeFacilities
    intent: List a company's real estate facilities
    question: What is the book value and public land price for each property a company owns?
  - id: getCompaniesByCodeRealEstate
    intent: Get a company's real estate book and market values
    question: What is the book value and market value of a company's real estate?
  phrasing_ops: 2
  slug: edinetdb-jp-real-estate-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Screener API from edinetdb-jp — 1 operation(s) for screener.
  name: edinetdb-jp Screener API
  phrasing_intents:
  - id: getScreener
    intent: Screen Japanese listed companies by financial conditions
    question: How do I find companies in a particular industry with ROE above a threshold?
  phrasing_ops: 1
  slug: edinetdb-jp-screener-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Search API from edinetdb-jp — 1 operation(s) for search.
  name: edinetdb-jp Search API
  phrasing_intents:
  - id: getSearch
    intent: Search listed companies
    question: How do I find a listed company by name or EDINET code?
  phrasing_ops: 1
  slug: edinetdb-jp-search-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Shareholders API from edinetdb-jp — 8 operation(s) for shareholders.
  name: edinetdb-jp Shareholders API
  phrasing_intents:
  - id: getCompaniesByCodeCrossShareholdings
    intent: List a company's cross-shareholdings
    question: Which companies does a given company own shares in?
  - id: getCompaniesByCodeMajorShareholders
    intent: List a company's top shareholders
    question: Who are the top shareholders of a company?
  - id: getCompaniesByCodeShareholderCategories
    intent: Show shareholder categories for a company
    question: How are a company's shareholders split by category?
  - id: getCompaniesByCodeShareholders
    intent: List a company's large shareholder reports
    question: Which large shareholders have filed reports on a company?
  - id: getShareholdersActivists
    intent: List activist shareholders' positions
    question: Which activist shareholders hold positions right now?
  - id: getShareholdersHistory
    intent: Show a shareholder's holding history
    question: How has a shareholder's position in a company changed over time?
  - id: getShareholdersSearch
    intent: Find companies a shareholder owns
    question: Which companies does a particular shareholder hold large stakes in?
  - id: getShareholdersTransactions
    intent: List recent share transactions by a shareholder
    question: What shares has a shareholder bought or sold recently?
  phrasing_ops: 8
  slug: edinetdb-jp-shareholders-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Subsidiaries API from edinetdb-jp — 5 operation(s) for subsidiaries.
  name: edinetdb-jp Subsidiaries API
  phrasing_intents:
  - id: getCompaniesByCodeGleifSubsidiaries
    intent: Find a parent company's GLEIF subsidiaries
    question: Which companies are in the GLEIF Level 2 subsidiaries list of a parent company?
  - id: getCompaniesByCodeParents
    intent: List a company's parent companies
    question: Who are the parent companies of a given company?
  - id: getCompaniesByCodeSubsidiaries
    intent: List a company's subsidiaries and related companies
    question: Which subsidiaries and related companies does a company have?
  - id: getCorporateMasterSearch
    intent: Search Japanese company names by legal number
    question: Can I find a Japanese company's legal number by its trade name?
  - id: getSubsidiariesSearch
    intent: Search the group company database by name
    question: How do I find a group company by name across all listed parents?
  phrasing_ops: 5
  slug: edinetdb-jp-subsidiaries-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The System API from edinetdb-jp — 2 operation(s) for system.
  name: edinetdb-jp System API
  phrasing_intents:
  - id: getStatus
    intent: Check the EDINET DB API status
    question: Is the EDINET DB API up and how fresh is the data?
  - id: getUsage
    intent: See my API key usage and limits
    question: How many requests has my API key used today and this month?
  phrasing_ops: 2
  slug: edinetdb-jp-system-api
- baseURL: https://edinetdb.jp/v1
  baseurl_source: declared
  description: The Watchlist API from edinetdb-jp — 1 operation(s) for watchlist.
  name: edinetdb-jp Watchlist API
  phrasing_intents:
  - id: deleteWatchlist
    intent: Remove a company from my watchlist
    question: How do I stop watching a company?
  - id: getWatchlist
    intent: List my watchlist
    question: Which companies am I watching on EDINET DB?
  - id: postWatchlist
    intent: Add a company to my watchlist
    question: How do I start watching a company's filings?
  phrasing_ops: 3
  slug: edinetdb-jp-watchlist-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/edinetdb-jp/capabilities/edinetdb-jp-capability-edges.yml
  title: edinetdb-jp Business Capability Map
  type: CapabilityMap
  url: capabilities/edinetdb-jp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edinetdb-jp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/edinetdb-jp/agentic-access/edinetdb-jp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edinetdb-jp-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/edinetdb-jp/rate-limits/edinetdb-jp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edinetdb-jp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edinetdb-jp/plans/edinetdb-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edinetdb-jp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/rules/edinetdb-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/edinetdb-jp-rules.yml
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/json-ld/edinetdb-jp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edinetdb-jp-context.jsonld
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/vocabulary/edinetdb-jp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edinetdb-jp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/data-model/edinetdb-jp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edinetdb-jp-data-model.yml
- group: build
  href: https://artifacts.apis.io/edinetdb-jp/cli/edinetdb-jp-cli.yml
  title: ''
  type: CLI
  url: cli/edinetdb-jp-cli.yml
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/conventions/edinetdb-jp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edinetdb-jp-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://edinetdb.jp/security
- group: auth
  href: https://artifacts.apis.io/edinetdb-jp/authentication/edinetdb-jp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edinetdb-jp-authentication.yml
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/errors/edinetdb-jp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edinetdb-jp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edinetdb-jp/conformance/edinetdb-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edinetdb-jp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edinetdb-jp/llms/edinetdb-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edinetdb-jp-llms.txt
- group: agent
  href: https://artifacts.apis.io/edinetdb-jp/well-known/edinetdb-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edinetdb-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/edinetdb-jp/hosts/edinetdb-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edinetdb-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/edinetdb-jp/vendors/edinetdb-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edinetdb-jp-vendors.yml
- group: build
  href: https://artifacts.apis.io/edinetdb-jp/packages/edinetdb-jp-packages.yml
  title: ''
  type: SDKs
  url: packages/edinetdb-jp-packages.yml
- group: build
  href: https://artifacts.apis.io/edinetdb-jp/packages/edinetdb-jp-packages.yml
  title: ''
  type: Packages
  url: packages/edinetdb-jp-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://edinetdb.jp/security
- group: company
  title: ''
  type: Newsroom
  url: https://edinetdb.jp/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edinetdb
- group: auth
  href: https://artifacts.apis.io/edinetdb-jp/security/edinetdb-jp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edinetdb-jp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/edinetdb-jp/security/edinetdb-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edinetdb-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edinetdb.jp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edinetdb.jp/developers
- group: docs
  title: ''
  type: Documentation
  url: https://edinetdb.jp/docs/guide
- group: docs
  title: ''
  type: APIReference
  url: https://edinetdb.jp/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://edinetdb.jp/developers
- group: operate
  title: ''
  type: Support
  url: https://edinetdb.jp/contact
- group: company
  title: ''
  type: Blog
  url: https://edinetdb.jp/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://edinetdb.jp/pricing
- group: start
  title: ''
  type: SignUp
  url: https://edinetdb.jp/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edinetdb.jp/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edinetdb.jp/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/edinetdb-jp/terms/edinetdb-jp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edinetdb-jp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edinetdb-jp/privacy/edinetdb-jp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edinetdb-jp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edinetdb-jp/eligibility/edinetdb-jp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edinetdb-jp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/edinetdb-jp/ai-preferences/edinetdb-jp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/edinetdb-jp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/edinetdb-jp/data-license/edinetdb-jp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edinetdb-jp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edinetdb/ai-berkshire-jp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edinetdb/dexter-jp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://edinetdb.jp/v1/openapi.json
  - status: 401
    url: https://edinetdb.jp/mcp
  - status: 401
    url: https://partner.edinetdb.jp/mcp
  - status: 200
    url: https://edinetdb.jp/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: EDINET DB provides free and paid access to structured financial data of approximately 3,800 publicly listed Japanese companies, sourced from the Financial Services Agency's EDINET filings. The service offers a REST API and MCP server delivering company financials, ratios, shareholder data, and IR documents, with AI‑enhanced analysis, scoring, and search capabilities. Data is updated daily and available in JSON, supporting both academic and commercial use.
finops:
- has_sources: true
  method: derived
  name: edinetdb-jp Finops
  primary_unit: ''
  service_category: ''
  slug: edinetdb-jp-finops
  template: true
image: https://edinetdb.jp/static/img/ogp-top-v2.png
json_schemas:
- name: AuditFee
  property_count: 41
  slug: edinetdb-jp-audit-fee
- name: BuybackProgram
  property_count: 40
  slug: edinetdb-jp-buyback-program
- name: Company
  property_count: 33
  slug: edinetdb-jp-company
- name: EarningsSummary
  property_count: 102
  slug: edinetdb-jp-earnings-summary
- name: Financial
  property_count: 191
  slug: edinetdb-jp-financial
- name: IRSectionProvenance
  property_count: 5
  slug: edinetdb-jp-irsection-provenance
- name: Ratio
  property_count: 97
  slug: edinetdb-jp-ratio
- name: Watchlist
  property_count: 6
  slug: edinetdb-jp-watchlist
jsonld:
- class_count: 17
  name: Edinetdb Jp Context
  property_count: 498
  slug: edinetdb-jp-context
layout: provider
modified: '2026-10-30'
name: edinetdb-jp
nav: Providers
network: true
overview: 'edinetdb-jp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Companies API, Corp API, Corporate Graph API, and 16 more. Tagged areas include Finance, Data, Japan, and EDINET.


  The edinetdb-jp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  edinetdb-jp''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
plans:
- name: edinetdb-jp Plans Pricing
  plan_count: 4
  slug: edinetdb-jp-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: edinetdb-jp Rate Limits
  slug: edinetdb-jp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: edinetdb-jp API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: edinetdb-jp-rules
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.92
  coverage:
    artifact_dirs: 40
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 78.4
    discoverability: 66.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edinetdb-jp/edinetdb-jp-2026-11-03T131316.png
security:
- kind: authentication
  name: edinetdb-jp Authentication
  slug: edinetdb-jp-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: edinetdb-jp Domain Security
  slug: edinetdb-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: edinetdb-jp Trust Center
  slug: edinetdb-jp-trust-center
  summary_line: SOC 2, ISO 27001
slug: edinetdb-jp
tags:
- Finance
- Data
- Japan
- EDINET
website: https://edinetdb.jp/
---
