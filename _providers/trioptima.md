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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Trioptima Agentic Access
  operation_count: 8
  slug: trioptima-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: Trioptima triResolve is a web-based portfolio reconciliation service for OTC derivatives. It normalizes trade data, reconciles all fields using an algorithmic match engine, and provides break workflow
  name: Trioptima triResolve Portfolio Reconciliation
  slug: triresolve
- baseURL: https://rates.trireduce.com
  baseurl_source: declared
  description: Compression cycle discovery and management
  name: Trioptima Cycles API
  slug: trioptima-cycles-api
- baseURL: https://rates.trireduce.com
  baseurl_source: declared
  description: Compression results and reports
  name: Trioptima Results API
  slug: trioptima-results-api
- baseURL: https://rates.trireduce.com
  baseurl_source: declared
  description: Risk data submission and delta ladder management
  name: Trioptima Risk API
  slug: trioptima-risk-api
- baseURL: https://rates.trireduce.com
  baseurl_source: declared
  description: Trade data submission and retrieval
  name: Trioptima Trades API
  slug: trioptima-trades-api
artifact_total: 54
collections:
- collection_type: open
  name: Trioptima triReduce Cycles API
  slug: open-trioptima-cycles-api
- collection_type: open
  name: Trioptima triReduce Cycles Results API
  slug: open-trioptima-results-api
- collection_type: open
  name: Trioptima triReduce Cycles Risk API
  slug: open-trioptima-risk-api
- collection_type: open
  name: Trioptima triReduce Cycles Trades API
  slug: open-trioptima-trades-api
- collection_type: open
  name: Trioptima triReduce API
  slug: open-trioptima-trireduce-api
common:
- group: commercial
  href: https://artifacts.apis.io/trioptima/plans/trioptima-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trioptima-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trioptima/rate-limits/trioptima-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trioptima-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trioptima/finops/trioptima-finops.yml
  title: ''
  type: FinOps
  url: finops/trioptima-finops.yml
- group: other
  href: https://artifacts.apis.io/trioptima/capabilities/trioptima-capability-edges.yml
  title: Trioptima Business Capability Map
  type: CapabilityMap
  url: capabilities/trioptima-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trioptima/agentic-access/trioptima-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trioptima-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trioptima/security/trioptima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trioptima-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trioptima/authentication/trioptima-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trioptima-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trioptima/scopes/trioptima-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trioptima-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://osttra.com/insights/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trioptima
- group: company
  title: OSTTRA (TriOptima Parent)
  type: Website
  url: https://osttra.com
- group: company
  title: TriOptima Logins
  type: Website
  url: https://osttra.com/login/trioptima-logins/
- group: docs
  title: triReduce API Documentation
  type: Documentation
  url: https://www.cmegroup.com/education/brochures-and-handbooks/trireduce-api
- group: docs
  title: Portfolio Compression Service
  type: Documentation
  url: https://osttra.com/services/optimisation/portfolio-compression/
- group: docs
  title: Portfolio Reconciliation Service
  type: Documentation
  url: https://osttra.com/services/trade-lifecycle-services/portfolio-reconciliation/
- group: build
  title: TriOptima GitHub Organization
  type: GitHub
  url: https://github.com/TriOptima
- group: build
  title: OSTTRA GitHub Organization
  type: GitHub
  url: https://github.com/osttra
- group: design
  href: https://artifacts.apis.io/trioptima/json-ld/trioptima-context.jsonld
  title: Trioptima JSON-LD Context
  type: JSONLDContext
  url: json-ld/trioptima-context.jsonld
- group: docs
  href: https://artifacts.apis.io/trioptima/json-schema/trioptima-compression-cycle-schema.json
  title: Compression Cycle JSON Schema
  type: JSONSchema
  url: json-schema/trioptima-compression-cycle-schema.json
- group: docs
  href: https://artifacts.apis.io/trioptima/json-schema/trioptima-trade-schema.json
  title: Trade JSON Schema
  type: JSONSchema
  url: json-schema/trioptima-trade-schema.json
- group: design
  href: https://artifacts.apis.io/trioptima/vocabulary/trioptima-vocabulary.yml
  title: Trioptima Vocabulary
  type: Vocabulary
  url: vocabulary/trioptima-vocabulary.yml
created: '2026-05-03'
description: Trioptima provides post-trade infrastructure services for the OTC derivatives market, including portfolio compression (triReduce), portfolio reconciliation (triResolve), and risk mitigation services. Originally founded in 2000, Trioptima became part of OSTTRA in 2021 — a joint venture combining MarkitServ, Traiana, TriOptima, and Reset to form a comprehensive post-trade services platform. Trioptima's services help financial institutions reduce counterparty risk, optimize capital requirements, and meet regulatory obligations across interest rate, credit, FX, and equity derivatives.
examples:
- key_count: 2
  name: Trioptima Get Cycle Results Example
  slug: trioptima-get-cycle-results-example
- key_count: 2
  name: Trioptima List Compression Cycles Example
  slug: trioptima-list-compression-cycles-example
- key_count: 2
  name: Trioptima Submit Cycle Trades Example
  slug: trioptima-submit-cycle-trades-example
features:
- name: Portfolio Compression (triReduce)
- name: Portfolio Reconciliation (triResolve)
- name: Collateral Management (triResolve Margin)
- name: Risk Mitigation
- name: Multilateral Compression
- name: Bilateral Compression
- name: Cleared IRS Compression
- name: Credit Default Swap Compression
- name: FX Forward Compression
- name: Break Workflow Management
- name: Dispute Resolution
- name: SWIFT Integration
- name: SFTP Data Transfer
- name: OAuth 2.0 Authentication
finops:
- has_sources: false
  method: generated
  name: Trioptima Finops
  primary_unit: request
  service_category: API
  slug: trioptima-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trioptima.png
integrations:
- name: SWIFT
- name: CLS (FX compression)
- name: LCH
- name: CME Clearing
- name: Eurex
- name: Bloomberg
- name: Traiana
- name: MarkitServ
json_schemas:
- name: Trioptima Compression Cycle
  property_count: 10
  slug: trioptima-compression-cycle
- name: Trioptima Trade
  property_count: 10
  slug: trioptima-trade
json_structures:
- name: Trioptima Compression Cycle Structure
  property_count: 0
  slug: trioptima-compression-cycle-structure
jsonld:
- class_count: 16
  name: Trioptima Context
  property_count: 17
  slug: trioptima-context
layout: provider
modified: '2026-05-19'
name: Trioptima
nav: Providers
network: true
overview: 'Trioptima publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cycles API, Results API, Risk API, and 2 more. Tagged areas include CME Group, Derivatives, Financial Services, OSTTRA, and Portfolio Compression.


  The Trioptima catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trioptima''s developer surface includes authentication, engineering blog, documentation, GitHub presence, and 17 more developer resources.'
plans:
- name: Trioptima Plans Pricing
  plan_count: 3
  slug: trioptima-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Trioptima Rate Limits
  slug: trioptima-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trioptima — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trioptima-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Trioptima API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: trioptima-rules
scopes:
- name: Trioptima Scopes
  scope_count: 2
  slug: trioptima-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 20.6
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 64.5
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trioptima/trioptima-2026-06-20T195722.png
security:
- kind: authentication
  name: Trioptima Authentication
  slug: trioptima-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Trioptima Domain Security
  slug: trioptima-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trioptima
solutions:
- name: Interest Rate Derivatives Post-Trade
- name: Credit Derivatives Post-Trade
- name: FX Derivatives Post-Trade
- name: Regulatory Compliance (EMIR, Dodd-Frank)
- name: Capital Optimization
- name: Counterparty Risk Reduction
tags:
- CME Group
- Derivatives
- Financial Services
- OSTTRA
- Portfolio Compression
- Post-Trade Services
- Reconciliation
- Risk Management
website: https://osttra.com
---
