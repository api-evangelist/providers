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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Synthetic population query API for Europe
  name: Hiasynth API
  slug: hiasynth-api
- baseURL: https://mcp.hiasynth.co
  baseurl_source: declared
  description: 'Hiasynth AB API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Hiasynth AB API
  slug: hiasynth-co-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/hiasynth-co/plans/hiasynth-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiasynth-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hiasynth-co/rules/hiasynth-co-rules.yml
  title: ''
  type: Spectral
  url: rules/hiasynth-co-rules.yml
- group: design
  href: https://artifacts.apis.io/hiasynth-co/json-ld/hiasynth-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hiasynth-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/hiasynth-co/vocabulary/hiasynth-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hiasynth-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hiasynth-co/data-model/hiasynth-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hiasynth-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/hiasynth-co/conformance/hiasynth-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiasynth-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hiasynth-co/llms/hiasynth-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiasynth-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/hiasynth-co/well-known/hiasynth-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hiasynth-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/hiasynth-co/hosts/hiasynth-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiasynth-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiasynth-co/vendors/hiasynth-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hiasynth-co-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hiasynth.co/news
- group: auth
  href: https://artifacts.apis.io/hiasynth-co/security/hiasynth-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiasynth-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hiasynth.co/
- group: docs
  title: ''
  type: Documentation
  url: https://hiasynth.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hiasynth.co/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://hiasynth.co/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://hiasynth.co/docs/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiasynth.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiasynth.co/terms
- group: operate
  title: ''
  type: Support
  url: https://hiasynth.co/docs/support
coverage:
  checked: '2026-11-12'
  detail: API reference page is a JavaScript‑rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://hiasynth.co/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Hiasynth AB provides a synthetic population model of Europe for AI applications. It offers a queryable dataset of over 540 million individuals across 40+ European countries, with detailed demographic, economic, and behavioral attributes. The platform enables AI assistants and market analysts to obtain grounded insights about consumer segments, regional trends, and future projections, supporting integration with Claude, ChatGPT, and other AI tools.
image: https://hiasynth.co/og/default.jpg
json_schemas:
- name: GetV1AttributesResponse
  property_count: 1
  slug: hiasynth-co-get-v1-attributes-response
- name: GetV1VersionResponse
  property_count: 2
  slug: hiasynth-co-get-v1-version-response
- name: PostV1QueryBatchRequest
  property_count: 1
  slug: hiasynth-co-post-v1-query-batch-request
- name: PostV1QueryBatchResponse
  property_count: 1
  slug: hiasynth-co-post-v1-query-batch-response
- name: PostV1QueryRequest
  property_count: 3
  slug: hiasynth-co-post-v1-query-request
jsonld:
- class_count: 5
  name: Hiasynth Co Context
  property_count: 8
  slug: hiasynth-co-context
layout: provider
modified: '2026-11-12'
name: Hiasynth AB
nav: Providers
network: true
overview: 'Hiasynth AB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include synthetic population, Market Analysis, Ai Data, and Europe.


  The Hiasynth AB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hiasynth AB''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 15 more developer resources.'
plans:
- name: Hiasynth AB Plans Pricing
  plan_count: 3
  slug: hiasynth-co-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hiasynth AB API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hiasynth-co-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 26.7
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 33.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiasynth-co/hiasynth-co-2026-12-08T214752.png
security:
- kind: domain-security
  name: Hiasynth AB Domain Security
  slug: hiasynth-co-domain-security
  summary_line: TLSv1.3
slug: hiasynth-co
tags:
- synthetic population
- Market Analysis
- Ai Data
- Europe
website: https://hiasynth.co/
---
