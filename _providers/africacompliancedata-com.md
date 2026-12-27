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
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: africacompliancedata-com Agentic Access
  operation_count: 29
  slug: africacompliancedata-com-agentic-access
  summary_line: 29 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.africacompliancedata.com
  baseurl_source: declared
  description: 'Coverage, full country profiles, your account and your Pro country pack. All plans (tax sections of the profile: Compliance, and Pro for the countries of its pack).'
  name: africacompliancedata-com Countries API
  phrasing_intents:
  - id: getAccount
    intent: Check my key's plan and quota
    question: What plan is my API key on and how many countries can I read?
  - id: getCountryPack
    intent: List the countries in my Pro pack
    question: Which countries are in my Pro country pack?
  - id: setCountryPack
    intent: Set the countries in my Pro pack
    question: How do I change which countries my Pro key reads tax data for?
  - id: listCountries
    intent: List all countries with coverage
    question: Which countries have tax coverage and what does each feature cover?
  - id: getCountryProfile
    intent: Get a country's full compliance profile
    question: What does the full compliance profile of one country include?
  phrasing_ops: 5
  slug: africacompliancedata-com-countries-api
- baseURL: https://api.africacompliancedata.com
  baseurl_source: declared
  description: All plans, including calendar feeds; the holiday watch from Developer up.
  name: africacompliancedata-com Holidays and business days API
  phrasing_intents:
  - id: getHolidayWatch
    intent: Watch announced and moon-sighted holidays
    question: Which moon-sighted holidays are announced or estimated for the next week?
  - id: getPublicHolidays
    intent: List a country's public holidays
    question: What are the national holidays in Kenya for 2025?
  - id: getHolidayCalendarFeed
    intent: Get a country's holidays as an iCalendar feed
    question: Can I subscribe to a national holiday calendar as an iCalendar feed?
  - id: isBusinessDay
    intent: Check if a date is a working day
    question: Is a given date a working day in Nigeria?
  - id: countBusinessDays
    intent: Count working days between two dates
    question: How many working days are there between two dates in South Africa?
  - id: addBusinessDays
    intent: Add working days to a date
    question: What date is 10 working days after a given day in Kenya?
  phrasing_ops: 6
  slug: africacompliancedata-com-holidays-and-business-days-api
- baseURL: https://api.africacompliancedata.com
  baseurl_source: declared
  description: Signed country-year bundles for computing on your own machine (the SDKs' private mode). Holiday parts on all plans; tax parts on Pro (countries of its pack) and Compliance.
  name: africacompliancedata-com Private mode API
  phrasing_intents:
  - id: getCountryBundle
    intent: Get a country's holidays and tax bundle
    question: What holidays and business days does a country have for a given year?
  phrasing_ops: 1
  slug: africacompliancedata-com-private-mode-api
- baseURL: https://api.africacompliancedata.com
  baseurl_source: declared
  description: No key needed.
  name: africacompliancedata-com Public API
  phrasing_intents:
  - id: getPublicHolidayFeed
    intent: Get a country's national holidays as an iCalendar feed
    question: Can I subscribe to a country's national holidays as an iCalendar feed?
  phrasing_ops: 1
  slug: africacompliancedata-com-public-api
- baseURL: https://api.africacompliancedata.com
  baseurl_source: declared
  description: Pro (countries of its pack) and Compliance plans; the finance-law digest is Compliance only.
  name: africacompliancedata-com Tax data API
  phrasing_intents:
  - id: getVat
    intent: Get VAT rates and thresholds for a country
    question: What is the standard VAT rate in Nigeria?
  - id: getVatHistory
    intent: Get a country's VAT rate history
    question: How has the VAT rate in South Africa changed over time?
  - id: getWithholdingTax
    intent: Get withholding tax rates for a country
    question: What withholding tax applies to royalty payments in Kenya?
  - id: getTaxTreaties
    intent: Get a country's tax treaty withholding rates
    question: What is the treaty withholding rate from Kenya to the Netherlands?
  - id: getFinanceLaw
    intent: Read the latest finance law digest for a country
    question: What business tax changes were in the latest finance law for Nigeria?
  - id: getPayrollTax
    intent: Get PAYE income tax bands for a country
    question: What are the PAYE tax bands for employees in Kenya?
  - id: getSocialSecurity
    intent: Get social security contribution rates for a country
    question: What social security contributions do employers pay in Kenya?
  - id: validateTaxIdFormatPost
    intent: Check a tax ID format in the request body
    question: How do I check a tax ID format without exposing it in the URL?
  phrasing_ops: 11
  slug: africacompliancedata-com-tax-data-api
- baseURL: https://api.africacompliancedata.com
  baseurl_source: declared
  description: 'Signed notifications when a country''s data changes, and the change log (every changed value with its reason): Developer and Pro for holiday changes, Compliance for every change.'
  name: africacompliancedata-com Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks and their last delivery result
    question: Which webhooks are set up on my key and did they deliver?
  - id: createWebhook
    intent: Add a webhook for VAT or withholding tax events
    question: How do I get VAT rate history delivered to a URL?
  - id: deleteWebhook
    intent: Delete a webhook and its queued events
    question: How do I stop a webhook from receiving events?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook right now?
  - id: getChanges
    intent: Read the change log of VAT and withholding tax values
    question: What changed in VAT rates and withholding tax treaties recently?
  phrasing_ops: 5
  slug: africacompliancedata-com-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Africacompliancedata Com Webhooks
  slug: africacompliancedata-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/africacompliancedata-com/capabilities/africacompliancedata-com-capability-edges.yml
  title: africacompliancedata-com Business Capability Map
  type: CapabilityMap
  url: capabilities/africacompliancedata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/africacompliancedata-com/agentic-access/africacompliancedata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/africacompliancedata-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/africacompliancedata-com/rate-limits/africacompliancedata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/africacompliancedata-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/africacompliancedata-com/plans/africacompliancedata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/africacompliancedata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/rules/africacompliancedata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/africacompliancedata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/json-ld/africacompliancedata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/africacompliancedata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/vocabulary/africacompliancedata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/africacompliancedata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/africacompliancedata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/asyncapi/africacompliancedata-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/africacompliancedata-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/data-model/africacompliancedata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/africacompliancedata-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/africacompliancedata-com/security/africacompliancedata-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/africacompliancedata-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/africacompliancedata-com/authentication/africacompliancedata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/africacompliancedata-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/errors/africacompliancedata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/africacompliancedata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/africacompliancedata-com/conformance/africacompliancedata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/africacompliancedata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/africacompliancedata-com/llms/africacompliancedata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/africacompliancedata-com-llms.txt
- group: build
  href: https://artifacts.apis.io/africacompliancedata-com/mcp/africacompliancedata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/africacompliancedata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/africacompliancedata-com/mcp/africacompliancedata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/africacompliancedata-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/africacompliancedata-com/well-known/africacompliancedata-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/africacompliancedata-com-security.txt
- group: auth
  href: https://artifacts.apis.io/africacompliancedata-com/well-known/africacompliancedata-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/africacompliancedata-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/africacompliancedata-com/well-known/africacompliancedata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/africacompliancedata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/africacompliancedata-com/hosts/africacompliancedata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/africacompliancedata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/africacompliancedata-com/vendors/africacompliancedata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/africacompliancedata-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/africacompliancedata-com/packages/africacompliancedata-com-packages.yml
  title: ''
  type: SDKs
  url: packages/africacompliancedata-com-packages.yml
- group: build
  href: https://artifacts.apis.io/africacompliancedata-com/packages/africacompliancedata-com-packages.yml
  title: ''
  type: Packages
  url: packages/africacompliancedata-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://africacompliancedata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://africacompliancedata.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://africacompliancedata.com/docs
- group: auth
  href: https://artifacts.apis.io/africacompliancedata-com/security/africacompliancedata-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/africacompliancedata-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/africacompliancedata-com/security/africacompliancedata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/africacompliancedata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://africacompliancedata.com/
- group: commercial
  href: https://artifacts.apis.io/africacompliancedata-com/terms/africacompliancedata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/africacompliancedata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/africacompliancedata-com/privacy/africacompliancedata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/africacompliancedata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/africacompliancedata-com/eligibility/africacompliancedata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/africacompliancedata-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/africacompliancedata-com/ai-preferences/africacompliancedata-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/africacompliancedata-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/africacompliancedata-com/data-license/africacompliancedata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/africacompliancedata-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://africacompliancedata.com/openapi.json
  - status: null
    url: https://api.africacompliancedata.com/openapi.json
  - status: 401
    url: https://africacompliancedata.com/mcp
  - status: 401
    url: https://api.africacompliancedata.com/mcp
  - status: 401
    url: https://africacompliancedata.com/v1/graphql
  - status: 401
    url: https://api.africacompliancedata.com/v1/graphql
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Africa Compliance Data provides a public API and dataset covering holidays, business days, VAT rates, withholding tax, tax identification formats, filing deadlines, payroll tax and social‑security rates for all 54 African countries, sourced from official government publications and updated regularly.
finops:
- has_sources: true
  method: derived
  name: africacompliancedata-com Finops
  primary_unit: subscription
  service_category: ''
  slug: africacompliancedata-com-finops
  template: false
image: https://africacompliancedata.com/brand/og.png
json_schemas:
- name: Change
  property_count: 12
  slug: africacompliancedata-com-change
- name: ContributionPeriod
  property_count: 24
  slug: africacompliancedata-com-contribution-period
- name: CountryBundle
  property_count: 3
  slug: africacompliancedata-com-country-bundle
- name: CountryPack
  property_count: 7
  slug: africacompliancedata-com-country-pack
- name: CountrySummary
  property_count: 4
  slug: africacompliancedata-com-country-summary
- name: Coverage
  property_count: 0
  slug: africacompliancedata-com-coverage
- name: DataRevision
  property_count: 0
  slug: africacompliancedata-com-data-revision
- name: EnvelopeBase
  property_count: 8
  slug: africacompliancedata-com-envelope-base
- name: Holiday
  property_count: 11
  slug: africacompliancedata-com-holiday
- name: PayrollTaxPeriod
  property_count: 12
  slug: africacompliancedata-com-payroll-tax-period
- name: RateOnDate
  property_count: 16
  slug: africacompliancedata-com-rate-on-date
- name: Source
  property_count: 7
  slug: africacompliancedata-com-source
- name: TaxIdRules
  property_count: 2
  slug: africacompliancedata-com-tax-id-rules
jsonld:
- class_count: 17
  name: Africacompliancedata Com Context
  property_count: 84
  slug: africacompliancedata-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.africacompliancedata.com.
  name: africacompliancedata-com MCP Server
  slug: africacompliancedata-com-mcp-yml
modified: '2026-10-30'
name: africacompliancedata-com
nav: Providers
network: true
overview: 'africacompliancedata-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Countries API, Holidays and business days API, Private mode API, and 3 more. Tagged areas include Africa, Compliance, Tax, Holidays, and Data.


  The africacompliancedata-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  africacompliancedata-com''s developer surface includes authentication, API reference, and 33 more developer resources.'
plans:
- name: africacompliancedata-com Plans Pricing
  plan_count: 4
  slug: africacompliancedata-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: africacompliancedata-com Rate Limits
  slug: africacompliancedata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: africacompliancedata-com API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 3
  slug: africacompliancedata-com-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.95
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/africacompliancedata-com/africacompliancedata-com-2026-11-03T120333.png
security:
- kind: authentication
  name: africacompliancedata-com Authentication
  slug: africacompliancedata-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: africacompliancedata-com Domain Security
  slug: africacompliancedata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: africacompliancedata-com Vulnerability Disclosure
  slug: africacompliancedata-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-countries
  slug: africacompliancedata-com-list-countries
  url: https://artifacts.apis.io/africacompliancedata-com/skills/africacompliancedata-com-list-countries.md
slug: africacompliancedata-com
tags:
- Africa
- Compliance
- Tax
- Holidays
- Data
website: https://africacompliancedata.com/
---
