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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified REST API and MCP gateway for agency partners and developers offering search, data cleaning, feeds & GEO, and virtual try-on.
  name: discoverGPT
  slug: discovergpt
- baseURL: https://api.vairetail.com
  baseurl_source: declared
  description: visualAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: visualAI API
  slug: vairetail-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/vairetail-com/plans/vairetail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vairetail-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vairetail-com/rules/vairetail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vairetail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vairetail-com/json-ld/vairetail-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vairetail-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vairetail-com/vocabulary/vairetail-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vairetail-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vairetail-com/data-model/vairetail-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vairetail-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vairetail-com/conformance/vairetail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vairetail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vairetail-com/llms/vairetail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vairetail-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vairetail-com/well-known/vairetail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vairetail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vairetail-com/hosts/vairetail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vairetail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vairetail-com/vendors/vairetail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vairetail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vairetail-com/security/vairetail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vairetail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vairetail.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vairetail.com/
- group: company
  title: ''
  type: Blog
  url: https://vairetail.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://vairetail.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vairetail.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://vairetail.com/about
coverage:
  checked: '2026-11-27'
  detail: GraphQL endpoint https://api.vairetail.com/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.vairetail.com/graphql
  - status: 401
    url: https://api.vairetail.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-27'
description: visualAI provides AI-powered product discovery solutions for e-commerce merchants, enabling natural‑language, color, and image search across Shopify stores. Founded by serial entrepreneur Joe Monastiero, the platform combines multimodal computer vision and large language models to deliver fast, accurate product recommendations, boosting conversion and shopper satisfaction. visualAI also offers a suite of GPT‑based tools such as shopperGPT, studioGPT, cleanerGPT, and catalogGPT, all designed to enhance catalog enrichment and search experiences.
json_schemas:
- name: GetApiV1CleanerProductsResponse
  property_count: 12
  slug: vairetail-com-get-api-v1-cleaner-products-response
- name: GetApiV1DemoQueriesResponse
  property_count: 9
  slug: vairetail-com-get-api-v1-demo-queries-response
- name: GetApiV1SearchlookupTrendingResponse
  property_count: 9
  slug: vairetail-com-get-api-v1-searchlookup-trending-response
- name: GetApiV1VisibilityProductsResponse
  property_count: 5
  slug: vairetail-com-get-api-v1-visibility-products-response
- name: GetApiV1VisibilityScoreResponse
  property_count: 7
  slug: vairetail-com-get-api-v1-visibility-score-response
- name: PostApiV1CleanerProductsResponse
  property_count: 12
  slug: vairetail-com-post-api-v1-cleaner-products-response
jsonld:
- class_count: 94
  name: Vairetail Com Context
  property_count: 117
  slug: vairetail-com-context
layout: provider
modified: '2026-11-27'
name: visualAI
nav: Providers
network: true
overview: 'visualAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Product Discovery, Shopify, and Computer Vision.


  The visualAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  visualAI''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
plans:
- name: visualAI Plans Pricing
  plan_count: 20
  slug: vairetail-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: visualAI API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: vairetail-com-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 27.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: visualAI Domain Security
  slug: vairetail-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vairetail-com
tags:
- Artificial Intelligence
- E-Commerce
- Product Discovery
- Shopify
- Computer Vision
website: https://vairetail.com/
---
