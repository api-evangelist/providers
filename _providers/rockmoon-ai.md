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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Financial statements and related data API documented at Rockmoon developer portal.
  name: Rockmoon API
  slug: rockmoon-api
- description: 'Rockmoon core API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rockmoon core API
  slug: core-api
- description: 'Rockmoon financials API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rockmoon financials API
  slug: financials-api
- description: 'Rockmoon segments API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rockmoon segments API
  slug: segments-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/rockmoon-ai/capabilities/rockmoon-ai-capability-edges.yml
  title: Rockmoon Business Capability Map
  type: CapabilityMap
  url: capabilities/rockmoon-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rockmoon-ai/plans/rockmoon-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rockmoon-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rockmoon-ai/rules/rockmoon-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rockmoon-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rockmoon-ai/json-ld/rockmoon-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rockmoon-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rockmoon-ai/vocabulary/rockmoon-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rockmoon-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rockmoon-ai/data-model/rockmoon-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rockmoon-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rockmoon-ai/authentication/rockmoon-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rockmoon-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/rockmoon-ai/conformance/rockmoon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rockmoon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rockmoon-ai/llms/rockmoon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rockmoon-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rockmoon-ai/hosts/rockmoon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rockmoon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rockmoon-ai/vendors/rockmoon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rockmoon-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.rockmoon.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.rockmoon.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://api.rockmoon.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.rockmoon.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.rockmoon.ai/docs/mcp
- group: auth
  href: https://artifacts.apis.io/rockmoon-ai/security/rockmoon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rockmoon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rockmoon.ai/
created: '2026-11-23'
description: Rockmoon provides MCP-native financial data for AI agents, covering US, Japan, and Korea. It offers audited fundamental data for over 30,000 listed companies back to 2009, with traceability to original XBRL filings. The service includes statements, segments, insider trades, holdings, and more, delivered via a single schema and API, with free tier and paid plans.
json_schemas:
- name: GetV1CompaniesSearchResponse
  property_count: 2
  slug: rockmoon-ai-get-v1-companies-search-response
- name: GetV1CompanyTickerResponse
  property_count: 18
  slug: rockmoon-ai-get-v1-company-ticker-response
- name: GetV1FinancialsTickerCashFlowResponse
  property_count: 5
  slug: rockmoon-ai-get-v1-financials-ticker-cash-flow-response
- name: GetV1FinancialsTickerIncomeResponse
  property_count: 37
  slug: rockmoon-ai-get-v1-financials-ticker-income-response
- name: GetV1FinancialsTickerResponse
  property_count: 9
  slug: rockmoon-ai-get-v1-financials-ticker-response
- name: GetV1SegmentsTickerBalanceSheetResponse
  property_count: 13
  slug: rockmoon-ai-get-v1-segments-ticker-balance-sheet-response
- name: GetV1SegmentsTickerCashFlowResponse
  property_count: 13
  slug: rockmoon-ai-get-v1-segments-ticker-cash-flow-response
- name: GetV1SegmentsTickerResponse
  property_count: 6
  slug: rockmoon-ai-get-v1-segments-ticker-response
- name: GetV1SegmentsTickerTrendResponse
  property_count: 4
  slug: rockmoon-ai-get-v1-segments-ticker-trend-response
- name: PostAuthRegisterResponse
  property_count: 4
  slug: rockmoon-ai-post-auth-register-response
jsonld:
- class_count: 10
  name: Rockmoon Ai Context
  property_count: 33
  slug: rockmoon-ai-context
layout: provider
modified: '2026-11-23'
name: Rockmoon
nav: Providers
network: true
overview: 'Rockmoon is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, financials API, segments API, and 1 more. Tagged areas include Financial Data, Artificial Intelligence, MCP, XBRL, and Audited.


  The Rockmoon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rockmoon''s developer surface includes authentication, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Rockmoon Plans Pricing
  plan_count: 1
  slug: rockmoon-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Rockmoon API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: rockmoon-ai-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 8.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 26.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 31.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rockmoon Authentication
  slug: rockmoon-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rockmoon Domain Security
  slug: rockmoon-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rockmoon-ai
tags:
- Financial Data
- Artificial Intelligence
- MCP
- XBRL
- Audited
website: https://rockmoon.ai/
---
