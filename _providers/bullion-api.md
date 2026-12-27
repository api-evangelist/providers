---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Bullion API API API from Bullion API — 3 operation(s) for bullion api api.
  name: Bullion API Bullion API API
  slug: bullion-api-bullion-api-api-api
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Central Bank Gold API from Bullion API — 1 operation(s) for central bank gold.
  name: Bullion API Central Bank Gold API
  slug: bullion-api-central-bank-gold-api
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Central Bank Reserves API from Bullion API — 1 operation(s) for central bank reserves.
  name: Bullion API Central Bank Reserves API
  slug: bullion-api-central-bank-reserves-api
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Countries API from Bullion API — 1 operation(s) for countries.
  name: Bullion API Countries API
  slug: bullion-api-countries-api
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Gold API from Bullion API — 1 operation(s) for gold.
  name: Bullion API Gold API
  slug: bullion-api-gold-api
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Portfolio API from Bullion API — 2 operation(s) for portfolio.
  name: Bullion API Portfolio API
  slug: bullion-api-portfolio-api
- baseURL: https://api.bullionapi.dev
  baseurl_source: declared
  description: The Silver API from Bullion API — 1 operation(s) for silver.
  name: Bullion API Silver API
  slug: bullion-api-silver-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/bullion-api/mcp/bullion-api-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/bullion-api-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/bullion-api/plans/bullion-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bullion-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bullion-api/rules/bullion-api-rules.yml
  title: ''
  type: Spectral
  url: rules/bullion-api-rules.yml
- group: design
  href: https://artifacts.apis.io/bullion-api/json-ld/bullion-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bullion-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/bullion-api/vocabulary/bullion-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bullion-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bullion-api/data-model/bullion-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bullion-api-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bullion-api/security/bullion-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bullion-api-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bullion-api/conformance/bullion-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bullion-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bullion-api/llms/bullion-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bullion-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/bullion-api/well-known/bullion-api-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bullion-api-status-security.txt
- group: auth
  href: https://artifacts.apis.io/bullion-api/well-known/bullion-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bullion-api-security.txt
- group: auth
  href: https://artifacts.apis.io/bullion-api/well-known/bullion-api-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bullion-api-api-security.txt
- group: agent
  href: https://artifacts.apis.io/bullion-api/well-known/bullion-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bullion-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/bullion-api/hosts/bullion-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bullion-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/bullion-api/vendors/bullion-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bullion-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bullionapi.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bullionapi.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bullionapi.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bullionapi.dev/pricing
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/678099-be195d32-b9c5-469d-9d24-38af8bc946d6
- group: start
  title: ''
  type: Login
  url: https://bullionapi.dev/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.bullionapi.dev`
- group: auth
  href: https://artifacts.apis.io/bullion-api/security/bullion-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bullion-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bullion-api/security/bullion-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bullion-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bullionapi.dev
- group: docs
  title: ''
  type: Documentation
  url: https://bullionapi.dev/docs
- group: commercial
  href: https://artifacts.apis.io/bullion-api/terms/bullion-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bullion-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bullion-api/privacy/bullion-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bullion-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bullion-api/eligibility/bullion-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bullion-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bullion-api/ai-preferences/bullion-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bullion-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bullion-api/data-license/bullion-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bullion-api-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://bullionapi.dev/openapi.json
  - status: null
    url: https://api.bullionapi.dev/openapi.json
  - status: null
    url: https://status.bullionapi.dev/openapi.json
  - status: 401
    url: https://api.bullionapi.dev/mcp
  - status: 200
    url: https://bullionapi.dev
  reason: partner-login
  state: gated
created: '2026-10-14'
description: Bullion API provides real-time gold spot prices and historical data for developers. It offers cached price observations in over 150 currencies, a simple REST endpoint, and a free tier with 30 monthly requests. The service targets apps needing indicative valuations, charts, and market data without requiring credit cards.
finops:
- has_sources: true
  method: derived
  name: Bullion API Finops
  primary_unit: subscription
  service_category: ''
  slug: bullion-api-finops
  template: false
image: https://bullionapi.dev/opengraph-image
json_schemas:
- name: GetV1CentralBankGoldDeResponse
  property_count: 3
  slug: bullion-api-get-v1-central-bank-gold-de-response
- name: GetV1CentralBankReservesGbResponse
  property_count: 7
  slug: bullion-api-get-v1-central-bank-reserves-gb-response
- name: GetV1CountriesUkResponse
  property_count: 5
  slug: bullion-api-get-v1-countries-uk-response
- name: GetV1GoldGoldidResponse
  property_count: 5
  slug: bullion-api-get-v1-gold-goldid-response
- name: GetV1SilverConsumptionResponse
  property_count: 6
  slug: bullion-api-get-v1-silver-consumption-response
- name: GetV1V1IdResponse
  property_count: 3
  slug: bullion-api-get-v1-v1-id-response
jsonld:
- class_count: 8
  name: Bullion Api Context
  property_count: 18
  slug: bullion-api-context
layout: provider
modified: '2026-10-14'
name: Bullion API
nav: Providers
network: true
overview: 'Bullion API is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Bullion API API, Central Bank Gold API, Central Bank Reserves API, and 4 more. Tagged areas include Company, Gold, Prices, Finance, and Data.


  The Bullion API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bullion API''s developer surface includes pricing, documentation, and 29 more developer resources.'
plans:
- name: Bullion API Plans Pricing
  plan_count: 3
  slug: bullion-api-plans-pricing
- name: Bullion API Price Estimates
  plan_count: 0
  slug: bullion-api-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Bullion API API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: bullion-api-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 43.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.2
    catalog_earned_first_party: 12.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 26.6
    developer_ergonomics: 18.6
    discoverability: 90.0
    operational_transparency: 28.6
  previous_composite: 46.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bullion-api/bullion-api-2026-11-03T122754.png
security:
- kind: domain-security
  name: Bullion API Domain Security
  slug: bullion-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bullion API Vulnerability Disclosure
  slug: bullion-api-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bullion-api
tags:
- Company
- Gold
- Prices
- Finance
- Data
website: https://bullionapi.dev
---
