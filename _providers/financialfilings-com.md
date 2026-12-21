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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Public company filing data API as described in the developer reference.
  name: Financial Filings API
  slug: financial-filings-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Your own API usage and spend. Free, never billed.
  name: FinancialFilings Account API
  slug: financialfilings-com-account-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: 'Lets an AI agent get its own API key: sign up, check status, ask the owner to confirm, add a card.'
  name: FinancialFilings Agent Account API
  slug: financialfilings-com-agent-account-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Company profiles, identifiers and financials.
  name: FinancialFilings Companies API
  slug: financialfilings-com-companies-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Supported countries.
  name: FinancialFilings Countries API
  slug: financialfilings-com-countries-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: The 11 filing categories (FRCF). Every filing type belongs to one.
  name: FinancialFilings Filing Categories API
  slug: financialfilings-com-filing-categories-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Every filing type we classify filings into.
  name: FinancialFilings Filing Types API
  slug: financialfilings-com-filing-types-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Find filings and read their documents and content.
  name: FinancialFilings Filings API
  slug: financialfilings-com-filings-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Standardized income statement, balance sheet and cash flow data, and the dictionary of line items.
  name: FinancialFilings Financial Data API
  slug: financialfilings-com-financial-data-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Browse the ISIC industry classification.
  name: FinancialFilings ISIC Classifications API
  slug: financialfilings-com-isic-classifications-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Look up the company behind an ISIN.
  name: FinancialFilings ISINs API
  slug: financialfilings-com-isins-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Supported filing languages.
  name: FinancialFilings Languages API
  slug: financialfilings-com-languages-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: 'Exchange listings per company: venue, ticker and FIGI.'
  name: FinancialFilings Security Listings API
  slug: financialfilings-com-security-listings-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: The original sources of filings.
  name: FinancialFilings Sources API
  slug: financialfilings-com-sources-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: The companies you follow. Filters and webhooks can use it.
  name: FinancialFilings Watchlist API
  slug: financialfilings-com-watchlist-api
- baseURL: https://api.financialreports.eu
  baseurl_source: declared
  description: Create and manage webhook subscriptions, and inspect their deliveries.
  name: FinancialFilings Webhooks (Management) API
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
    artifact_dirs: 40
    catalog_earned: 64.8
    catalog_earned_first_party: 16.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 54.6
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 53.1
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
  schema_version: 0.42.1
  scored_at: '2026-12-20'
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
slug: financialfilings-com
tags:
- Company
- Financial Data
- Filings
- Market Data
- Research
website: https://financialfilings.com/
---
