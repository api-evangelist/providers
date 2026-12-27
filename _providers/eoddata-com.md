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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EODData Agentic Access
  operation_count: 23
  slug: eoddata-com-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://api.eoddata.com
  baseurl_source: declared
  description: 'REST API for historical end-of-day quotes, exchange and symbol metadata, splits, dividends, company profiles, fundamentals and technical indicators. Every request is authenticated by appending apiKey '
  name: EODData API
  slug: eoddata-api
- description: SOAP XML web service for exchange lists, symbol lists, historical end-of-day data and splits, aimed at trading applications and resellers; free for Platinum members, with commercial packages by arrang
  name: EODData XML Web Service
  slug: eoddata-xml-web-service
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/eoddata-com/capabilities/eoddata-com-capability-edges.yml
  title: EODData Business Capability Map
  type: CapabilityMap
  url: capabilities/eoddata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eoddata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/eoddata-com/agentic-access/eoddata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eoddata-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eoddata-com/rate-limits/eoddata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eoddata-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eoddata-com/plans/eoddata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eoddata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eoddata-com/rules/eoddata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eoddata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eoddata-com/json-ld/eoddata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eoddata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eoddata-com/vocabulary/eoddata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eoddata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eoddata-com/data-model/eoddata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eoddata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/eoddata-com/conventions/eoddata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eoddata-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eoddata-com/authentication/eoddata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eoddata-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/eoddata-com/errors/eoddata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eoddata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eoddata-com/conformance/eoddata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eoddata-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/eoddata-com/hosts/eoddata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eoddata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eoddata-com/vendors/eoddata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eoddata-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://eoddata.com/Register.aspx
- group: auth
  href: https://artifacts.apis.io/eoddata-com/security/eoddata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eoddata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eoddata.com
- group: docs
  title: ''
  type: Documentation
  url: https://eoddata.com/products/api.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eoddata.com/about/terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eoddata.com/about/privacy.aspx
- group: operate
  title: ''
  type: Support
  url: https://eoddata.com/support/faq.aspx
- group: start
  title: ''
  type: GettingStarted
  url: https://eoddata.com/products/api.aspx
- group: commercial
  title: ''
  type: Pricing
  url: https://eoddata.com/products/default.aspx
- group: start
  title: ''
  type: Login
  url: https://eoddata.com/Login.aspx
- group: docs
  title: ''
  type: APIReference
  url: https://api.eoddata.com/scalar/
created: '2026-11-14'
description: EODData (EODData, LLC) provides end-of-day and historical market data for stocks, ETFs, mutual funds, indices, forex and crypto across a wide range of global exchanges. Its REST API at api.eoddata.com, documented with a published OpenAPI 3.0 contract and a Scalar reference, serves exchange and symbol metadata, end-of-day quotes, splits, dividends, company profiles, fundamentals and technical indicators, authenticated with an apiKey query parameter. A legacy SOAP XML Web Service (ws.eoddata.com/data.asmx, with WSDL) serves the same data for trading applications. Access is tiered by membership level, from free to paid monthly plans.
json_schemas:
- name: Exchange
  property_count: 13
  slug: eoddata-com-exchange
- name: Fundamental2
  property_count: 29
  slug: eoddata-com-fundamental2
- name: Profile2
  property_count: 18
  slug: eoddata-com-profile2
- name: Quote
  property_count: 17
  slug: eoddata-com-quote
- name: Symbol
  property_count: 23
  slug: eoddata-com-symbol
- name: Technical2
  property_count: 70
  slug: eoddata-com-technical2
jsonld:
- class_count: 14
  name: Eoddata Com Context
  property_count: 148
  slug: eoddata-com-context
layout: provider
modified: '2026-12-03'
name: EODData
nav: Providers
network: true
overview: 'EODData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Stock Data, Historical Data, Intraday Data, Data Feed, and Market Data.


  The EODData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EODData''s developer surface includes authentication, signup flow, documentation, support, getting-started guide, pricing, API reference, and 19 more developer resources.'
plans:
- name: EODData Plans Pricing
  plan_count: 5
  slug: eoddata-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 10
  name: EODData Rate Limits
  slug: eoddata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: EODData API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: eoddata-com-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 50.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 45.9
    discoverability: 62.5
    operational_transparency: 28.6
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: EODData Authentication
  slug: eoddata-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EODData Domain Security
  slug: eoddata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: corporate-actions
  slug: eoddata-com-corporate-actions
  url: https://artifacts.apis.io/eoddata-com/skills/eoddata-com-corporate-actions.md
- name: get-end-of-day-quotes
  slug: eoddata-com-get-end-of-day-quotes
  url: https://artifacts.apis.io/eoddata-com/skills/eoddata-com-get-end-of-day-quotes.md
slug: eoddata-com
tags:
- Stock Data
- Historical Data
- Intraday Data
- Data Feed
- Market Data
- Fundamentals
- Technical Indicators
- SOAP
website: https://eoddata.com
---
