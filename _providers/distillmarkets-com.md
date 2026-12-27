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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Form 13F holdings data as a REST API: who holds a ticker, what a manager holds, quarter-over-quarter changes, and Schedule 13D/13G beneficial owners. SEC EDGAR source.'
  name: 13F holdings API
  slug: 13f-holdings-api
- description: 'Restated and revised figures from SEC filings as an API: original value, revised value, both EDGAR accessions, and the change type. Companion to the public restatements page.'
  name: Restatements API
  slug: restatements-api
- description: 'REST API for SEC EDGAR filings by ticker: form type, filing date, accession number, document URL and 8-K item codes. Free key, JSON, US domestic filers.'
  name: SEC filings API
  slug: sec-filings-api
- description: 'XBRL financial data from SEC 10-K and 10-Q filings as a REST API: latest fundamentals per ticker, trailing-year aggregates, and the XBRL concept behind every number.'
  name: XBRL financial data API
  slug: xbrl-financial-data-api
- baseURL: https://api.distillmarkets.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'distillmarkets-com API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: distillmarkets-com API
  slug: distillmarkets-com-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/distillmarkets-com/capabilities/distillmarkets-com-capability-edges.yml
  title: distillmarkets-com Business Capability Map
  type: CapabilityMap
  url: capabilities/distillmarkets-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/distillmarkets-com/plans/distillmarkets-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/distillmarkets-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/distillmarkets-com/rules/distillmarkets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/distillmarkets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/distillmarkets-com/json-ld/distillmarkets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/distillmarkets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/distillmarkets-com/vocabulary/distillmarkets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/distillmarkets-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/distillmarkets-com/data-model/distillmarkets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/distillmarkets-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/distillmarkets-com/changelog/distillmarkets-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/distillmarkets-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/distillmarkets-com/conformance/distillmarkets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/distillmarkets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/distillmarkets-com/llms/distillmarkets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distillmarkets-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/distillmarkets-com/well-known/distillmarkets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/distillmarkets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/distillmarkets-com/hosts/distillmarkets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/distillmarkets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/distillmarkets-com/vendors/distillmarkets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/distillmarkets-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.distillmarkets.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.distillmarkets.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.distillmarkets.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.distillmarkets.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.distillmarkets.com\\\
- group: auth
  href: https://artifacts.apis.io/distillmarkets-com/security/distillmarkets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distillmarkets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distillmarkets.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.distillmarkets.com/docs
- group: operate
  title: ''
  type: Support
  url: https://www.distillmarkets.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.distillmarkets.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.distillmarkets.com/docs
- group: commercial
  href: https://artifacts.apis.io/distillmarkets-com/terms/distillmarkets-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/distillmarkets-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/distillmarkets-com/privacy/distillmarkets-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/distillmarkets-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/distillmarkets-com/eligibility/distillmarkets-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/distillmarkets-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/distillmarkets-com/ai-preferences/distillmarkets-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/distillmarkets-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/distillmarkets-com/data-license/distillmarkets-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/distillmarkets-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: API spec endpoints on https://api.distillmarkets.com return 401 Unauthorized, indicating authentication is required to access contracts.
  evidence:
  - status: 401
    url: https://api.distillmarkets.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-10-30'
description: Distill Markets provides point-in-time SEC fundamentals and 13F institutional ownership data via a robust API, delivering the entire universe of filings as they stood at any quarter-end since 2009, with survivorship completeness and benchmarked accuracy against EDGAR.
image: https://www.distillmarkets.com/og.png
json_schemas:
- name: GetApiV1AnonymousAsofResponse
  property_count: 6
  slug: distillmarkets-com-get-api-v1-anonymous-asof-response
- name: GetApiV1SecFactsAaplResponse
  property_count: 5
  slug: distillmarkets-com-get-api-v1-sec-facts-aapl-response
- name: GetApiV1SecFilingsAaplResponse
  property_count: 8
  slug: distillmarkets-com-get-api-v1-sec-filings-aapl-response
- name: GetApiV1SecFundamentalsFundamentalidResponse
  property_count: 12
  slug: distillmarkets-com-get-api-v1-sec-fundamentals-fundamentalid-response
- name: GetApiV1SecFundamentalsKhcAsOf20190131Response
  property_count: 6
  slug: distillmarkets-com-get-api-v1-sec-fundamentals-khc-as-of20190131-response
- name: GetApiV1SecManagersVanguardResponse
  property_count: 9
  slug: distillmarkets-com-get-api-v1-sec-managers-vanguard-response
jsonld:
- class_count: 6
  name: Distillmarkets Com Context
  property_count: 36
  slug: distillmarkets-com-context
layout: provider
modified: '2026-10-30'
name: distillmarkets-com
nav: Providers
network: true
overview: 'distillmarkets-com is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, SEC, and Artificial Intelligence.


  The distillmarkets-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  distillmarkets-com''s developer surface includes changelog, documentation, support, pricing, API reference, and 23 more developer resources.'
plans:
- name: distillmarkets-com Plans Pricing
  plan_count: 4
  slug: distillmarkets-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: distillmarkets-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: distillmarkets-com-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    base: 40.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/distillmarkets-com/distillmarkets-com-2026-11-03T130806.png
security:
- kind: domain-security
  name: distillmarkets-com Domain Security
  slug: distillmarkets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: distillmarkets-com
tags:
- Company
- Finance
- Data
- SEC
- Artificial Intelligence
website: https://distillmarkets.com/
---
