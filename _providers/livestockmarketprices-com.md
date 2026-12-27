---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Livestock Market Prices Agentic Access
  operation_count: 10
  slug: livestockmarketprices-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Benchmarks API from Livestock Market Prices — 1 operation(s) for benchmarks.
  name: Livestock Market Prices Benchmarks API
  slug: livestockmarketprices-com-benchmarks-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Coverage API from Livestock Market Prices — 1 operation(s) for coverage.
  name: Livestock Market Prices Coverage API
  slug: livestockmarketprices-com-coverage-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Data API from Livestock Market Prices — 1 operation(s) for data.
  name: Livestock Market Prices Data API
  slug: livestockmarketprices-com-data-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Healthz API from Livestock Market Prices — 1 operation(s) for healthz.
  name: Livestock Market Prices Healthz API
  slug: livestockmarketprices-com-healthz-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Methodologies API from Livestock Market Prices — 2 operation(s) for methodologies.
  name: Livestock Market Prices Methodologies API
  slug: livestockmarketprices-com-methodologies-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Openapi.json API from Livestock Market Prices — 1 operation(s) for openapi.json.
  name: Livestock Market Prices Openapi.json API
  slug: livestockmarketprices-com-openapi-json-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Prices API from Livestock Market Prices — 1 operation(s) for prices.
  name: Livestock Market Prices Prices API
  slug: livestockmarketprices-com-prices-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Reports API from Livestock Market Prices — 1 operation(s) for reports.
  name: Livestock Market Prices Reports API
  slug: livestockmarketprices-com-reports-api
- baseURL: https://livestockmarketprices.com
  baseurl_source: declared
  description: The Valuations API from Livestock Market Prices — 1 operation(s) for valuations.
  name: Livestock Market Prices Valuations API
  slug: livestockmarketprices-com-valuations-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/livestockmarketprices-com/capabilities/livestockmarketprices-com-capability-edges.yml
  title: Livestock Market Prices Business Capability Map
  type: CapabilityMap
  url: capabilities/livestockmarketprices-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livestockmarketprices-com/agentic-access/livestockmarketprices-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livestockmarketprices-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/livestockmarketprices-com/plans/livestockmarketprices-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livestockmarketprices-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livestockmarketprices-com/rules/livestockmarketprices-com-rules.yml
  title: ''
  type: Spectral
  url: rules/livestockmarketprices-com-rules.yml
- group: design
  href: https://artifacts.apis.io/livestockmarketprices-com/json-ld/livestockmarketprices-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livestockmarketprices-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/livestockmarketprices-com/vocabulary/livestockmarketprices-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livestockmarketprices-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/livestockmarketprices-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/livestockmarketprices-com/data-model/livestockmarketprices-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livestockmarketprices-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/livestockmarketprices-com/errors/livestockmarketprices-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livestockmarketprices-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livestockmarketprices-com/conformance/livestockmarketprices-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livestockmarketprices-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livestockmarketprices-com/llms/livestockmarketprices-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livestockmarketprices-com-llms.txt
- group: other
  href: https://artifacts.apis.io/livestockmarketprices-com/hosts/livestockmarketprices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livestockmarketprices-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/livestockmarketprices-com/vendors/livestockmarketprices-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livestockmarketprices-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livestockmarketprices.com/terms
- group: operate
  title: ''
  type: Support
  url: https://livestockmarketprices.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livestockmarketprices.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://livestockmarketprices.com/pricing
- group: start
  title: ''
  type: Login
  url: https://livestockmarketprices.com/account/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://livestockmarketprices.com/developers
- group: auth
  href: https://artifacts.apis.io/livestockmarketprices-com/authentication/livestockmarketprices-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livestockmarketprices-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/livestockmarketprices-com/security/livestockmarketprices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livestockmarketprices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livestockmarketprices.com/
created: '2026-11-17'
description: Livestock Market Prices offers a comprehensive view of livestock auction prices across the United States. The platform provides current barn reports, market links, historical data, price comparisons, and source records, helping producers, traders, and analysts stay informed about market trends and make better decisions.
image: https://livestockmarketprices.com/social/lmp-link-preview-v1.png
json_schemas:
- name: CoverageResponse
  property_count: 3
  slug: livestockmarketprices-com-coverage-response
- name: MethodologiesResponse
  property_count: 3
  slug: livestockmarketprices-com-methodologies-response
- name: PricesResponse
  property_count: 3
  slug: livestockmarketprices-com-prices-response
- name: ReportResponse
  property_count: 3
  slug: livestockmarketprices-com-report-response
- name: ValuationRequest
  property_count: 4
  slug: livestockmarketprices-com-valuation-request
- name: ValuationResponse
  property_count: 3
  slug: livestockmarketprices-com-valuation-response
jsonld:
- class_count: 18
  name: Livestockmarketprices Com Context
  property_count: 82
  slug: livestockmarketprices-com-context
layout: provider
modified: '2026-11-17'
name: Livestock Market Prices
nav: Providers
network: true
overview: 'Livestock Market Prices publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Benchmarks API, Coverage API, Data API, and 6 more. Tagged areas include Livestock, Agriculture, Market Data, and Prices.


  The Livestock Market Prices catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Livestock Market Prices'' developer surface includes support, pricing, API reference, authentication, and 18 more developer resources.'
plans:
- name: Livestock Market Prices Plans Pricing
  plan_count: 2
  slug: livestockmarketprices-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Livestock Market Prices API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: livestockmarketprices-com-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 25.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livestockmarketprices-com/livestockmarketprices-com-2026-12-08T225024.png
security:
- kind: authentication
  name: Livestock Market Prices Authentication
  slug: livestockmarketprices-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Livestock Market Prices Domain Security
  slug: livestockmarketprices-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: livestockmarketprices-com-get-prices-csv
  slug: livestockmarketprices-com-get-prices-csv
  url: https://artifacts.apis.io/livestockmarketprices-com/skills/livestockmarketprices-com-get-prices-csv.md
slug: livestockmarketprices-com
tags:
- Livestock
- Agriculture
- Market Data
- Prices
website: https://livestockmarketprices.com/
---
