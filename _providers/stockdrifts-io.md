---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: StockDrifts Agentic Access
  operation_count: 33
  slug: stockdrifts-io-agentic-access
  summary_line: 33 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api2.stockdrifts.io
  baseurl_source: declared
  description: The holdings API from StockDrifts — 9 operation(s) for holdings.
  name: StockDrifts Holdings API
  slug: stockdrifts-io-holdings-api
- baseURL: https://api2.stockdrifts.io
  baseurl_source: declared
  description: The insiders-jp API from StockDrifts — 10 operation(s) for insiders-jp.
  name: StockDrifts Insiders Jp API
  slug: stockdrifts-io-insiders-jp-api
- baseURL: https://api2.stockdrifts.io
  baseurl_source: declared
  description: The insiders-kr API from StockDrifts — 10 operation(s) for insiders-kr.
  name: StockDrifts Insiders Kr API
  slug: stockdrifts-io-insiders-kr-api
- baseURL: https://api2.stockdrifts.io
  baseurl_source: declared
  description: The kpi API from StockDrifts — 1 operation(s) for kpi.
  name: StockDrifts Kpi API
  slug: stockdrifts-io-kpi-api
- baseURL: https://api2.stockdrifts.io
  baseurl_source: declared
  description: The screen API from StockDrifts — 2 operation(s) for screen.
  name: StockDrifts Screen API
  slug: stockdrifts-io-screen-api
- baseURL: https://api2.stockdrifts.io
  baseurl_source: declared
  description: The transcripts API from StockDrifts — 1 operation(s) for transcripts.
  name: StockDrifts Transcripts API
  slug: stockdrifts-io-transcripts-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/stockdrifts-io/capabilities/stockdrifts-io-capability-edges.yml
  title: StockDrifts Business Capability Map
  type: CapabilityMap
  url: capabilities/stockdrifts-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stockdrifts-io/agentic-access/stockdrifts-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stockdrifts-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stockdrifts-io/plans/stockdrifts-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stockdrifts-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/rules/stockdrifts-io-rules.yml
  title: ''
  type: Spectral
  url: rules/stockdrifts-io-rules.yml
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/json-ld/stockdrifts-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stockdrifts-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/vocabulary/stockdrifts-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stockdrifts-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/data-model/stockdrifts-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stockdrifts-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/conventions/stockdrifts-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stockdrifts-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stockdrifts-io/authentication/stockdrifts-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stockdrifts-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/errors/stockdrifts-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stockdrifts-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stockdrifts-io/conformance/stockdrifts-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stockdrifts-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stockdrifts-io/llms/stockdrifts-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockdrifts-io-llms.txt
- group: other
  href: https://artifacts.apis.io/stockdrifts-io/hosts/stockdrifts-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stockdrifts-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stockdrifts-io/vendors/stockdrifts-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stockdrifts-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.stockdrifts.io/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stockdrifts.io/docs#mcp
- group: auth
  href: https://artifacts.apis.io/stockdrifts-io/security/stockdrifts-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockdrifts-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockdrifts.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stockdrifts.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.stockdrifts.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stockdrifts.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.stockdrifts.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stockdrifts.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stockdrifts.io/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.stockdrifts.io/support
created: '2026-11-26'
description: StockDrifts provides an AI‑powered stock research platform that aggregates chart patterns, company KPIs, fund holdings, earnings calls, and insider activity into a unified dashboard. Users can explore datasets, run custom screens, and integrate the data via a public API and MCP (Machine‑Control‑Protocol) endpoints. The service targets investors, analysts, and developers seeking automated insights for better decision‑making.
image: https://www.stockdrifts.io/og-home-2026-11.png
json_schemas:
- name: CatalystRecordRow
  property_count: 14
  slug: stockdrifts-io-catalyst-record-row
- name: InsiderPlanDetail
  property_count: 27
  slug: stockdrifts-io-insider-plan-detail
- name: JPShareholdingReport
  property_count: 39
  slug: stockdrifts-io-jpshareholding-report
- name: JPStockSummaryMatRow
  property_count: 29
  slug: stockdrifts-io-jpstock-summary-mat-row
- name: SectorExposureRow
  property_count: 16
  slug: stockdrifts-io-sector-exposure-row
- name: StockSummaryMatRow
  property_count: 33
  slug: stockdrifts-io-stock-summary-mat-row
jsonld:
- class_count: 38
  name: Stockdrifts Io Context
  property_count: 265
  slug: stockdrifts-io-context
layout: provider
modified: '2026-11-26'
name: StockDrifts
nav: Providers
network: true
overview: 'StockDrifts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Holdings API, Insiders Jp API, Insiders Kr API, and 3 more. Tagged areas include Finance, Artificial Intelligence, Stock Research, Data Platform, and Investor.


  The StockDrifts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StockDrifts'' developer surface includes authentication, signup flow, getting-started guide, documentation, API reference, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: StockDrifts Plans Pricing
  plan_count: 4
  slug: stockdrifts-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: StockDrifts API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 4
  slug: stockdrifts-io-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 46.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: StockDrifts Authentication
  slug: stockdrifts-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StockDrifts Domain Security
  slug: stockdrifts-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stockdrifts-io
tags:
- Finance
- Artificial Intelligence
- Stock Research
- Data Platform
- Investor
website: https://stockdrifts.io/
---
