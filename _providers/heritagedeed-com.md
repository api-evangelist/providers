---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI title search and environmental records API.
  name: HeritageDeed API
  slug: heritagedeed-api
- baseURL: https://heritagedeed.com/api
  baseurl_source: declared
  description: 'Public-records title search for covered US counties (https://heritagedeed.com/title-search): owner of record, deeds, mortgages matched to releases, liens, lis pendens, court records, tax status and fl'
  name: HeritageDeed AI Title Search API API
  slug: heritagedeed-ai-title-search-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/rules/heritagedeed-com-rules.yml
  title: ''
  type: Spectral
  url: rules/heritagedeed-com-rules.yml
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/json-ld/heritagedeed-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heritagedeed-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/vocabulary/heritagedeed-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heritagedeed-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/conformance/heritagedeed-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heritagedeed-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/heritagedeed-com/plans/heritagedeed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heritagedeed-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/data-model/heritagedeed-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heritagedeed-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/conventions/heritagedeed-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/heritagedeed-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/conventions/heritagedeed-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heritagedeed-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/heritagedeed-com/errors/heritagedeed-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heritagedeed-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/heritagedeed-com/llms/heritagedeed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heritagedeed-com-llms.txt
- group: other
  href: https://artifacts.apis.io/heritagedeed-com/hosts/heritagedeed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heritagedeed-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heritagedeed-com/vendors/heritagedeed-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heritagedeed-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heritagedeed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heritagedeed.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://heritagedeed.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://heritagedeed.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://heritagedeed.com/developers
- group: auth
  href: https://artifacts.apis.io/heritagedeed-com/security/heritagedeed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heritagedeed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heritagedeed.com/
created: '2026-11-11'
description: HeritageDeed runs AI title searches on public records and delivers PDF and JSON reports within minutes. It covers deeds, mortgages, liens, court filings, and tax status across many US counties and states, offering transparent pricing starting at $49 per report. The service does not sell or underwrite title insurance, focusing solely on providing fast, AI‑generated summaries and risk scores for property title information.
image: https://heritagedeed.com/og/default.jpg
json_schemas:
- name: AccountPatch
  property_count: 3
  slug: heritagedeed-com-account-patch
- name: KeyCreateIn
  property_count: 5
  slug: heritagedeed-com-key-create-in
- name: PrecheckIn
  property_count: 4
  slug: heritagedeed-com-precheck-in
- name: V1OrderIn
  property_count: 7
  slug: heritagedeed-com-v1-order-in
- name: WatchCheckoutIn
  property_count: 1
  slug: heritagedeed-com-watch-checkout-in
- name: WatchIn
  property_count: 4
  slug: heritagedeed-com-watch-in
jsonld:
- class_count: 12
  name: Heritagedeed Com Context
  property_count: 22
  slug: heritagedeed-com-context
layout: provider
modified: '2026-11-11'
name: HeritageDeed
nav: Providers
network: true
overview: 'HeritageDeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including AI Title Search API API, and 1 more. Tagged areas include Real Estate, Artificial Intelligence, Title Search, Property Data, and US Counties.


  The HeritageDeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HeritageDeed''s developer surface includes pricing, engineering blog, API reference, and 16 more developer resources.'
plans:
- name: HeritageDeed Plans Pricing
  plan_count: 8
  slug: heritagedeed-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: HeritageDeed API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 10
  slug: heritagedeed-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: HeritageDeed Domain Security
  slug: heritagedeed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heritagedeed-com
tags:
- Real Estate
- Artificial Intelligence
- Title Search
- Property Data
- US Counties
website: https://heritagedeed.com/
---
