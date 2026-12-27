---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: na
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://scalarfield.io
  baseurl_source: declared
  description: Search and retrieve economic event definitions, snapshot-aware historical release data, insider trades (SEC Form 4), politician trades (Senate and House disclosures) and 13-F institutional holdings vi
  name: Scalar Data API
  slug: scalar-data-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/scalar-field/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/scalar-field/rate-limits/scalar-field-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalar-field-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scalar-field/plans/scalar-field-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalar-field-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scalar-field/rules/scalar-field-rules.yml
  title: ''
  type: Spectral
  url: rules/scalar-field-rules.yml
- group: design
  href: https://artifacts.apis.io/scalar-field/json-ld/scalar-field-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scalar-field-context.jsonld
- group: design
  href: https://artifacts.apis.io/scalar-field/vocabulary/scalar-field-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scalar-field-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scalar-field/data-model/scalar-field-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scalar-field-data-model.yml
- group: design
  href: https://artifacts.apis.io/scalar-field/conventions/scalar-field-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scalar-field-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scalar-field/security/scalar-field-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scalar-field-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scalar-field/authentication/scalar-field-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalar-field-authentication.yml
- group: design
  href: https://artifacts.apis.io/scalar-field/errors/scalar-field-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scalar-field-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scalar-field/conformance/scalar-field-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalar-field-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scalar-field/llms/scalar-field-scalar-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalar-field-scalar-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalar-field/llms/scalar-field-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalar-field-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalar-field/llms/scalar-field-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalar-field-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/scalar-field/hosts/scalar-field-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scalar-field-hosts.yml
- group: build
  href: https://artifacts.apis.io/scalar-field/integrations/scalar-field-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scalar-field-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scalar-field/vendors/scalar-field-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scalar-field-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scalar-field/security/scalar-field-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalar-field-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scalarfield.io/
- group: docs
  title: ''
  type: Documentation
  url: https://scalarfield.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://scalarfield.io/scalar-data/documentation/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://scalarfield.io/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://scalarfield.io/plans
- group: company
  title: ''
  type: Blog
  url: https://blog.scalarfield.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalarfield.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalarfield.io/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://scalarfield.io/cybersecurity-policy
- group: company
  title: ''
  type: About
  url: https://scalarfield.io/about
- group: other
  title: ''
  type: X
  url: https://x.com/scalar_field_
- group: agent
  title: ''
  type: LLMsTxt
  url: https://scalarfield.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://scalarfield.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://scalarfield.io/cybersecurity-policy
created: '2026-12-23'
description: Scalar Field is a Y Combinator-backed AI agentic trading platform where users build agents to research markets, backtest strategies, monitor market-moving events and connect user-defined trading logic to brokerage, DeFi and prediction-market venues such as Alpaca, Robinhood, Public.com, Hyperliquid, Jupiter DEX, Polymarket and Kalshi. It also publishes the Scalar Data API, a JSON POST API for economic event definitions, snapshot-aware historical release data, SEC Form 4 insider trades, congressional trades and 13-F institutional holdings, authenticated with a per-user api_key query parameter.
image: https://w9pqoe0za7uitnaf.public.blob.vercel-storage.com/og/opengraph-image.png
json_schemas:
- name: PostScalarDataGetEconomicHistoryResponse
  property_count: 19
  slug: scalar-field-post-scalar-data-get-economic-history-response
- name: PostScalarDataGetInsiderTradesRequest
  property_count: 7
  slug: scalar-field-post-scalar-data-get-insider-trades-request
- name: PostScalarDataGetInsiderTradesResponse
  property_count: 15
  slug: scalar-field-post-scalar-data-get-insider-trades-response
- name: PostScalarDataGetInstitutionalHoldingsResponse
  property_count: 20
  slug: scalar-field-post-scalar-data-get-institutional-holdings-response
- name: PostScalarDataGetPoliticianTradesRequest
  property_count: 7
  slug: scalar-field-post-scalar-data-get-politician-trades-request
- name: PostScalarDataGetPoliticianTradesResponse
  property_count: 16
  slug: scalar-field-post-scalar-data-get-politician-trades-response
jsonld:
- class_count: 9
  name: Scalar Field Context
  property_count: 17
  slug: scalar-field-context
layout: provider
modified: '2026-12-23'
name: Scalar Field
nav: Providers
network: true
overview: 'Scalar Field is listed with 1 API on the [APIs.io](https://apis.io/) network: Scalar Data API. Tagged areas include Company, Financial Data, Market Data, Trading, and Artificial Intelligence.


  The Scalar Field catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scalar Field''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: Scalar Field Plans Pricing
  plan_count: 3
  slug: scalar-field-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Scalar Field Rate Limits
  slug: scalar-field-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Scalar Field API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: scalar-field-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 20.6
      score: 39.8
      weight: 0.15
    base: 39.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scalar Field Authentication
  slug: scalar-field-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scalar Field Domain Security
  slug: scalar-field-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scalar Field Vulnerability Disclosure
  slug: scalar-field-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: scalar-field-economic-release-history
  slug: scalar-field-economic-release-history
  url: https://artifacts.apis.io/scalar-field/skills/scalar-field-economic-release-history.md
- name: scalar-field-ticker-smart-money
  slug: scalar-field-ticker-smart-money
  url: https://artifacts.apis.io/scalar-field/skills/scalar-field-ticker-smart-money.md
slug: scalar-field
tags:
- Company
- Financial Data
- Market Data
- Trading
- Artificial Intelligence
- Economic Data
- SEC Filings
- Agents
website: https://www.scalarfield.io/
---
