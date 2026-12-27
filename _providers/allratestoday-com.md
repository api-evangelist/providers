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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: allratestoday-com Agentic Access
  operation_count: 23
  slug: allratestoday-com-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- baseURL: https://allratestoday.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Authentication API from allratestoday-com — 1 operation(s) for authentication.
  name: allratestoday-com Authentication API
  phrasing_intents:
  - id: describeTrialKeys
    intent: Describe the trial-key contract
    question: What does the trial-key contract look like?
  - id: issueTrialKey
    intent: Issue a 100-call trial key
    question: Can an AI agent get a trial key without an account or email?
  phrasing_ops: 2
  slug: allratestoday-com-authentication-api
- baseURL: https://allratestoday.com
  baseurl_source: declared
  conformant_ops: 1
  description: Official reference rates as published by central banks and tax authorities (API key required)
  name: allratestoday-com Central Bank Rates API
  phrasing_intents:
  - id: listCentralBanks
    intent: List central banks and official sources
    question: Which central banks and tax authorities does the API cover?
  - id: compareCentralBankRates
    intent: Compare official rates across central banks
    question: What is the spread between central banks' latest official rates for a currency pair?
  - id: getCentralBankLatest
    intent: Get a central bank's latest official table
    question: What is the most recent official rate table a central bank published?
  - id: getCentralBankByDate
    intent: Get a central bank's official table for a date
    question: What did a central bank's official table look like on a specific date?
  - id: getCentralBankHistory
    intent: Get a central bank's official rate history
    question: Can I get a central bank's official rates over a date range?
  - id: getCentralBankAvailability
    intent: Get a central bank's publication calendar
    question: On which days does a central bank actually publish its official table?
  - id: listOpenCentralBanks
    intent: List official sources without an API key
    question: Which central banks and tax authorities can I check without an API key?
  - id: getOpenCentralBankLatest
    intent: Get a central bank's latest table without an API key
    question: Can I get a central bank's latest official table without an API key?
  phrasing_ops: 10
  slug: allratestoday-com-central-bank-rates-api
- baseURL: https://allratestoday.com
  baseurl_source: declared
  description: Drop-in JSON shapes for exchangeratesapi.io, Fixer, exchangerate.host and Frankfurter, served from the ECB reference table.
  name: allratestoday-com Compatibility API
  phrasing_intents:
  - id: compatLatest
    intent: Get the latest exchange rates in a legacy shape
    question: Can I get the latest exchange rates in the same JSON format as exchangeratesapi.io?
  - id: compatDatedOrRange
    intent: Get dated or range exchange rates in a legacy shape
    question: Can I fetch the exchange rate table for a specific date in a legacy format?
  phrasing_ops: 2
  slug: allratestoday-com-compatibility-api
- baseURL: https://allratestoday.com
  baseurl_source: declared
  conformant_ops: 1
  description: Live and historical mid-market rates (updated ~every 60 seconds)
  name: allratestoday-com Market Rates API
  phrasing_intents:
  - id: getRate
    intent: Get the live mid-market rate between two currencies
    question: What is the live mid-market rate between USD and EUR?
  - id: getHistoricalRates
    intent: Get a time series of historical market rates
    question: What were the mid-market rates for GBP to CAD over the last year?
  - id: getRatesV1
    intent: Get live and historical market rates
    question: What are the live mid-market rates from GBP to EUR, CAD and JPY?
  - id: getSymbols
    intent: List supported currencies
    question: Which currency codes, names and symbols are supported?
  phrasing_ops: 4
  slug: allratestoday-com-market-rates-api
- baseURL: https://allratestoday.com
  baseurl_source: declared
  conformant_ops: 4
  description: Keyless endpoints — no API key needed
  name: allratestoday-com Open Endpoints API
  phrasing_intents:
  - id: getSymbols
    intent: List supported currencies
    question: Which currency codes, names and symbols does the exchange rate API support?
  - id: listOpenCentralBanks
    intent: Catalogue every official source
    question: Which central banks and tax authorities does the API serve?
  - id: getOpenCentralBankLatest
    intent: Get the latest official table from a source
    question: What is the latest official exchange rate table from a central bank?
  - id: downloadCentralBankLatest
    intent: Download the latest official table
    question: Can I download the latest central bank table as CSV or XLSX?
  - id: getVisitorGeo
    intent: Detect the visitor's country and currency
    question: What country and currency does the API detect for my visitor's IP?
  - id: compatLatest
    intent: Get a legacy provider's rate shape
    question: Can I get the ECB table in the old exchangeratesapi.io JSON shape?
  - id: describeTrialKeys
    intent: Describe the trial-key contract
    question: What does the trial-key contract require to issue a free API key?
  - id: issueTrialKey
    intent: Self-issue a 100-call trial key
    question: Can an AI agent get a free trial API key without an account or email?
  phrasing_ops: 9
  slug: allratestoday-com-open-endpoints-api
- baseURL: https://allratestoday.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Reference Rate API from allratestoday-com — 4 operation(s) for reference rate.
  name: allratestoday-com Reference Rate API
  phrasing_intents:
  - id: getOpenReferenceRate
    intent: Get the daily reference rate (keyless)
    question: What was the mid-market USD reference rate for today?
  - id: getReferenceRateLatest
    intent: Get today's reference rate with sample counts
    question: What is the latest reference rate with its window low and high?
  - id: getReferenceRateByDate
    intent: Get the reference rate for a date
    question: What was the reference rate on a specific business day?
  - id: getReferenceRateHistory
    intent: Get a series of reference rates
    question: Can I get the reference rate for a currency over a date range?
  phrasing_ops: 4
  slug: allratestoday-com-reference-rate-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/allratestoday-com/capabilities/allratestoday-com-capability-edges.yml
  title: allratestoday-com Business Capability Map
  type: CapabilityMap
  url: capabilities/allratestoday-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/allratestoday-com/a2a/allratestoday-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allratestoday-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/allratestoday-com/agentic-access/allratestoday-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allratestoday-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/allratestoday-com/plans/allratestoday-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allratestoday-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allratestoday-com/rules/allratestoday-com-rules.yml
  title: ''
  type: Spectral
  url: rules/allratestoday-com-rules.yml
- group: design
  href: https://artifacts.apis.io/allratestoday-com/json-ld/allratestoday-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allratestoday-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/allratestoday-com/vocabulary/allratestoday-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allratestoday-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/allratestoday-com/data-model/allratestoday-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allratestoday-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/allratestoday-com/authentication/allratestoday-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allratestoday-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://allratestoday.com/status
- group: design
  href: https://artifacts.apis.io/allratestoday-com/lifecycle/allratestoday-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allratestoday-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allratestoday-com/errors/allratestoday-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allratestoday-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allratestoday-com/conformance/allratestoday-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allratestoday-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allratestoday-com/llms/allratestoday-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allratestoday-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/allratestoday-com/mcp/allratestoday-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allratestoday-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/allratestoday-com/well-known/allratestoday-com-publicapis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allratestoday-com-publicapis-security.txt
- group: auth
  href: https://artifacts.apis.io/allratestoday-com/well-known/allratestoday-com-clawhub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allratestoday-com-clawhub-security.txt
- group: agent
  href: https://artifacts.apis.io/allratestoday-com/well-known/allratestoday-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allratestoday-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/allratestoday-com/hosts/allratestoday-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allratestoday-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/allratestoday-com/vendors/allratestoday-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allratestoday-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/allratestoday-com/packages/allratestoday-com-packages.yml
  title: ''
  type: SDKs
  url: packages/allratestoday-com-packages.yml
- group: build
  href: https://artifacts.apis.io/allratestoday-com/packages/allratestoday-com-packages.yml
  title: ''
  type: Packages
  url: packages/allratestoday-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://allratestoday.com/docs/mcp-server/
- group: auth
  href: https://artifacts.apis.io/allratestoday-com/security/allratestoday-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allratestoday-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allratestoday.com/
- group: docs
  title: ''
  type: Documentation
  url: https://allratestoday.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://allratestoday.com/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://allratestoday.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://allratestoday.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://allratestoday.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allratestoday.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allratestoday.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://allratestoday.com/register
- group: start
  title: ''
  type: Login
  url: https://allratestoday.com/login
- group: start
  title: ''
  type: Sandbox
  url: https://allratestoday.com/playground
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AllRates-Today
- group: commercial
  href: https://artifacts.apis.io/allratestoday-com/terms/allratestoday-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allratestoday-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allratestoday-com/privacy/allratestoday-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allratestoday-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allratestoday-com/eligibility/allratestoday-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allratestoday-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allratestoday-com/ai-preferences/allratestoday-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allratestoday-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allratestoday-com/data-license/allratestoday-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allratestoday-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/allrates-today/openclaw-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/allrates-today/claude-code-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://allratestoday.com/.well-known/agent-skills/index.json
created: '2026-10-29'
description: AllRates Today provides comprehensive exchange rate data and financial APIs, offering real-time, historical, and central bank rates across multiple currencies. The platform supplies developers with reliable endpoints for currency conversion, rate lookup, and financial analytics, supporting various SDKs and integration guides. It emphasizes accuracy, extensive coverage, and easy-to-use documentation for fintech applications and services.
finops:
- has_sources: true
  method: derived
  name: allratestoday-com Finops
  primary_unit: subscription
  service_category: ''
  slug: allratestoday-com-finops
  template: false
image: https://allratestoday.com/og-image.png
json_schemas:
- name: CbPairDated
  property_count: 12
  slug: allratestoday-com-cb-pair-dated
- name: CbPair
  property_count: 10
  slug: allratestoday-com-cb-pair
- name: CbRate
  property_count: 4
  slug: allratestoday-com-cb-rate
- name: CbTableDated
  property_count: 7
  slug: allratestoday-com-cb-table-dated
- name: CbTable
  property_count: 5
  slug: allratestoday-com-cb-table
jsonld:
- class_count: 4
  name: Allratestoday Com Context
  property_count: 17
  slug: allratestoday-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at allratestoday.com.
  name: allratestoday-com MCP Server
  slug: allratestoday-com-mcp-yml
modified: '2026-10-29'
name: allratestoday-com
nav: Providers
network: true
overview: 'allratestoday-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Central Bank Rates API, Compatibility API, and 3 more. Tagged areas include Company, Fintech, Exchange Rates, and Data.


  The allratestoday-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  allratestoday-com''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: allratestoday-com Plans Pricing
  plan_count: 5
  slug: allratestoday-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: allratestoday-com API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 4
  slug: allratestoday-com-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.16
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 71.4
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allratestoday-com/allratestoday-com-2026-11-03T120650.png
security:
- kind: authentication
  name: allratestoday-com Authentication
  slug: allratestoday-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: allratestoday-com Domain Security
  slug: allratestoday-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: allratestoday-com
tags:
- Company
- Fintech
- Exchange Rates
- Data
website: https://allratestoday.com/
---
