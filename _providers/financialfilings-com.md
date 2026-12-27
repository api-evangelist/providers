---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 41.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public company filing data API as described in the developer reference.
  name: Financial Filings API
  slug: financial-filings-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Your own API usage and spend. Free, never billed.
  name: FinancialFilings Account API
  phrasing_intents:
  - id: usage_retrieve
    intent: Get API usage and spend
    question: How much have I spent on the API this billing cycle?
  phrasing_ops: 1
  slug: financialfilings-com-account-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: 'Lets an AI agent get its own API key: sign up, check status, ask the owner to confirm, add a card.'
  name: FinancialFilings Agent Account API
  phrasing_intents:
  - id: agentCheckoutLink
    intent: Get a card link for pay-as-you-go
    question: How does an AI agent add a card to pay for its API calls?
  - id: agentKeyClaim
    intent: Claim an existing account's key
    question: I got a 409 when signing up — how do I claim the account's key?
  - id: agentKeyRotate
    intent: Rotate the agent's API key
    question: Can I rotate my agent's API key to a new one?
  - id: agentOwnerConfirmation
    intent: Email the account owner for confirmation
    question: How does an agent get the owner to confirm the account?
  - id: agentSignup
    intent: Create an agent account and key
    question: How do I create an API key for my AI agent?
  - id: agentStatus
    intent: Check the agent account status
    question: Is my agent account funded and active?
  phrasing_ops: 6
  slug: financialfilings-com-agent-account-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Company profiles, identifiers and financials.
  name: FinancialFilings Companies API
  phrasing_intents:
  - id: companies_list
    intent: List companies
    question: Which companies are listed on a given exchange?
  - id: companies_retrieve
    intent: Get a company's details
    question: What are the details of a single company?
  - id: companies_dividends_retrieve
    intent: List a company's dividends
    question: What dividends has a company paid?
  - id: companies_financials_retrieve
    intent: Get a company's financials
    question: What are a company's income statement, balance sheet and cash flow?
  - id: companies_next_annual_report_retrieve
    intent: Predict a company's next annual report
    question: When is a company likely to publish its next annual report?
  - id: companies_segments_retrieve
    intent: Get a company's business segments
    question: How much revenue and profit does each business segment of a company generate?
  - id: companies_splits_retrieve
    intent: List a company's stock splits
    question: What stock splits has a company announced?
  - id: companies_merges_retrieve
    intent: List duplicate company merges
    question: Which duplicate company records have been merged?
  phrasing_ops: 9
  slug: financialfilings-com-companies-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Supported countries.
  name: FinancialFilings Countries API
  phrasing_intents:
  - id: countries_list
    intent: List supported countries
    question: Which countries are supported for company filings?
  - id: countries_retrieve
    intent: Get a supported country
    question: What details are available for one supported country?
  phrasing_ops: 2
  slug: financialfilings-com-countries-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: The 11 filing categories (FRCF). Every filing type belongs to one.
  name: FinancialFilings Filing Categories API
  phrasing_intents:
  - id: filing_categories_list
    intent: List standardized filing categories
    question: What are the 11 standardized disclosure categories for financial filings?
  - id: filing_categories_retrieve
    intent: Get a filing category by ID
    question: What does a specific filing category cover?
  phrasing_ops: 2
  slug: financialfilings-com-filing-categories-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Every filing type we classify filings into.
  name: FinancialFilings Filing Types API
  phrasing_intents:
  - id: filing_types_list
    intent: List filing types
    question: What kinds of filings can I look up for a company?
  - id: filing_types_retrieve
    intent: Get a filing type
    question: What does a particular filing type cover?
  phrasing_ops: 2
  slug: financialfilings-com-filing-types-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Find filings and read their documents and content.
  name: FinancialFilings Filings API
  phrasing_intents:
  - id: filings_list
    intent: List company filings
    question: Which 10-K filings did a company file in a given fiscal year?
  - id: filings_retrieve
    intent: Get a filing's details
    question: What are the details of one filing, such as its type and status?
  - id: filings_document_retrieve
    intent: Download a filing's main document
    question: How do I download the main document of a filing?
  - id: filings_history_retrieve
    intent: Get a filing's audit trail
    question: What changes were made to a filing over time?
  - id: filings_markdown_retrieve
    intent: Get a filing's processed Markdown
    question: How do I read the processed content of a filing in Markdown?
  - id: filings_markdown_search_retrieve
    intent: Search text within a filing's Markdown
    question: Can I find a word or phrase inside a filing without downloading its whole Markdown?
  phrasing_ops: 6
  slug: financialfilings-com-filings-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Standardized income statement, balance sheet and cash flow data, and the dictionary of line items.
  name: FinancialFilings Financial Data API
  phrasing_intents:
  - id: line_item_definitions_list
    intent: List financial statement line items
    question: What line items make up an income statement?
  - id: line_item_definitions_retrieve
    intent: Look up a financial statement line item
    question: What does a particular line item code mean?
  phrasing_ops: 2
  slug: financialfilings-com-financial-data-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Browse the ISIC industry classification.
  name: FinancialFilings ISIC Classifications API
  phrasing_intents:
  - id: isic_classes_list
    intent: List ISIC classes
    question: What ISIC classes exist for a given industry group?
  - id: isic_classes_retrieve
    intent: Get an ISIC class
    question: What does a particular ISIC class cover?
  - id: isic_divisions_list
    intent: List ISIC divisions
    question: Which ISIC divisions make up a given sector?
  - id: isic_divisions_retrieve
    intent: Get an ISIC division
    question: What does a particular ISIC division include?
  - id: isic_groups_list
    intent: List ISIC groups
    question: Which ISIC groups exist within a division?
  - id: isic_groups_retrieve
    intent: Get an ISIC group
    question: What does a particular ISIC group cover?
  - id: isic_sections_list
    intent: List ISIC sections
    question: What ISIC sections are there?
  - id: isic_sections_retrieve
    intent: Get an ISIC section
    question: What does a particular ISIC section cover?
  phrasing_ops: 8
  slug: financialfilings-com-isic-classifications-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Look up the company behind an ISIN.
  name: FinancialFilings ISINs API
  phrasing_intents:
  - id: isins_list
    intent: Search and resolve ISINs to companies
    question: How do I find the company behind an ISIN?
  - id: isins_retrieve
    intent: Get details for one ISIN
    question: What company and exchange does a given ISIN belong to?
  phrasing_ops: 2
  slug: financialfilings-com-isins-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Supported filing languages.
  name: FinancialFilings Languages API
  phrasing_intents:
  - id: languages_list
    intent: List languages available for filings
    question: Which languages can I use for company filings?
  - id: languages_retrieve
    intent: Get a language by ID
    question: What are the details of a language with a given ID?
  phrasing_ops: 2
  slug: financialfilings-com-languages-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: 'Exchange listings per company: venue, ticker and FIGI.'
  name: FinancialFilings Security Listings API
  phrasing_intents:
  - id: security_listings_list
    intent: List where a company's shares trade
    question: Which exchanges trade a company's shares, and what ticker does it use on each?
  - id: security_listings_retrieve
    intent: Get one security listing
    question: What exchange and FIGI does a specific security listing have?
  phrasing_ops: 2
  slug: financialfilings-com-security-listings-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: The original sources of filings.
  name: FinancialFilings Sources API
  phrasing_intents:
  - id: sources_list
    intent: List data sources
    question: Which data sources are available for company filings?
  - id: sources_retrieve
    intent: Get a data source
    question: What does a particular data source cover?
  phrasing_ops: 2
  slug: financialfilings-com-sources-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: The companies you follow. Filters and webhooks can use it.
  name: FinancialFilings Watchlist API
  phrasing_intents:
  - id: watchlist_retrieve
    intent: List companies on my watchlist
    question: Which companies are on my watchlist?
  - id: watchlist_companies_create
    intent: Add a company to my watchlist
    question: How do I add a company to my watchlist?
  - id: watchlist_companies_destroy
    intent: Remove a company from my watchlist
    question: How do I remove a company from my watchlist?
  - id: watchlist_companies_bulk_add_create
    intent: Add several companies to my watchlist
    question: Can I add up to 100 companies to my watchlist at once?
  - id: watchlist_companies_bulk_remove_create
    intent: Remove several companies from my watchlist
    question: Can I remove up to 100 companies from my watchlist in one call?
  phrasing_ops: 5
  slug: financialfilings-com-watchlist-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Create and manage webhook subscriptions, and inspect their deliveries.
  name: FinancialFilings Webhooks (Management) API
  phrasing_intents:
  - id: webhooks_list
    intent: List my webhooks
    question: Which webhooks are set up on my account?
  - id: webhooks_create
    intent: Create a webhook
    question: How do I get a webhook that posts every new filing to my server?
  - id: webhooks_retrieve
    intent: Get a webhook's settings
    question: What URL and settings does a specific webhook use?
  - id: webhooks_update
    intent: Replace a webhook's settings
    question: How do I change the URL a webhook posts to?
  - id: webhooks_partial_update
    intent: Change selected webhook settings
    question: Can I turn on ISINs on just one webhook without touching the others?
  - id: webhooks_destroy
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: webhooks_deliveries_retrieve
    intent: List a webhook's delivery attempts
    question: Which delivery attempts has a webhook made?
  - id: webhooks_delivery_detail_retrieve
    intent: Get one webhook delivery attempt
    question: What did a webhook actually send in one delivery attempt?
  phrasing_ops: 11
  slug: financialfilings-com-webhooks-management-api
artifact_total: 26
asyncapis:
- description: ''
  name: Financialfilings Com Webhooks
  slug: financialfilings-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/financialfilings-com/capabilities/financialfilings-com-capability-edges.yml
  title: FinancialFilings Business Capability Map
  type: CapabilityMap
  url: capabilities/financialfilings-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/financialfilings-com/plans/financialfilings-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/financialfilings-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/financialfilings-com/rules/financialfilings-com-rules.yml
  title: ''
  type: Spectral
  url: rules/financialfilings-com-rules.yml
- group: design
  href: https://artifacts.apis.io/financialfilings-com/json-ld/financialfilings-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/financialfilings-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/financialfilings-com/vocabulary/financialfilings-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/financialfilings-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/financialfilings-com/asyncapi/financialfilings-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/financialfilings-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/financialfilings-com/data-model/financialfilings-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/financialfilings-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/financialfilings-com/security/financialfilings-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/financialfilings-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/financialfilings-com/errors/financialfilings-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/financialfilings-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/financialfilings-com/conformance/financialfilings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/financialfilings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/financialfilings-com/llms/financialfilings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/financialfilings-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/financialfilings-com/well-known/financialfilings-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/financialfilings-com-security.txt
- group: agent
  href: https://artifacts.apis.io/financialfilings-com/well-known/financialfilings-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/financialfilings-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/financialfilings-com/hosts/financialfilings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/financialfilings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/financialfilings-com/vendors/financialfilings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/financialfilings-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://financialfilings.com/accounts/login/?next=%2Faccounts%2Fapi-dashboard%2F%3Fsource%3Dnavbar&source=navbar
- group: operate
  title: ''
  type: ChangeLog
  url: https://financialfilings.com/developers/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://financialfilings.com/mcp/
- group: auth
  href: https://artifacts.apis.io/financialfilings-com/security/financialfilings-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/financialfilings-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/financialfilings-com/security/financialfilings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/financialfilings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://financialfilings.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://financialfilings.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://financialfilings.com/developers/reference/
- group: docs
  title: ''
  type: APIReference
  url: https://financialfilings.com/api-solutions/
- group: commercial
  title: ''
  type: Pricing
  url: https://financialfilings.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://financialfilings.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://financialfilings.com/data-privacy/
- group: commercial
  href: https://artifacts.apis.io/financialfilings-com/terms/financialfilings-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/financialfilings-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/financialfilings-com/privacy/financialfilings-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/financialfilings-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/financialfilings-com/eligibility/financialfilings-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/financialfilings-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/financialfilings-com/ai-preferences/financialfilings-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/financialfilings-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/financialfilings-com/data-license/financialfilings-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/financialfilings-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://financialfilings.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.financialfilings.com/mcp
  - status: 200
    url: https://financialfilings.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: FinancialFilings provides a comprehensive index of public-company filings worldwide, offering both a free web interface and a typed REST API. Users can search companies, explore filings across 60 markets, and access datasets via JSON, Markdown, or PDF. The platform aggregates data from over 113 sources, supporting analytics, research, and compliance use cases.
finops:
- has_sources: true
  method: derived
  name: FinancialFilings Finops
  primary_unit: ''
  service_category: ''
  slug: financialfilings-com-finops
  template: true
image: https://financialfilings.com/og/general.png?title=Everything+public+companies+file%2C&subtitle=in+one+place.&v=2
jsonld:
- class_count: 88
  name: Financialfilings Com Context
  property_count: 224
  slug: financialfilings-com-context
layout: provider
modified: '2026-10-31'
name: FinancialFilings
nav: Providers
network: true
overview: 'FinancialFilings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Financial Filings API, Account API, Agent Account API, and 13 more. Tagged areas include Company, Financial Data, Filings, Market Data, and Research.


  The FinancialFilings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FinancialFilings'' developer surface includes changelog, getting-started guide, documentation, API reference, pricing, and 28 more developer resources.'
plans:
- name: FinancialFilings Plans Pricing
  plan_count: 1
  slug: financialfilings-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: FinancialFilings Rate Limits
  slug: financialfilings-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: FinancialFilings API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: financialfilings-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 20.6
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.42
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.8
    catalog_earned_first_party: 16.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 54.6
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 53.4
  provenance:
    conformance: derived
    contracts:
      callable: 93.8
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/financialfilings-com/financialfilings-com-2026-11-03T132014.png
security:
- kind: authentication
  name: FinancialFilings Authentication
  slug: financialfilings-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FinancialFilings Domain Security
  slug: financialfilings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FinancialFilings Vulnerability Disclosure
  slug: financialfilings-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: companies-list
  slug: financialfilings-com-companies-list
  url: https://artifacts.apis.io/financialfilings-com/skills/financialfilings-com-companies-list.md
slug: financialfilings-com
tags:
- Company
- Financial Data
- Filings
- Market Data
- Research
website: https://financialfilings.com/
---
