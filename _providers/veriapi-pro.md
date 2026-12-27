---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Türkiye için tek anahtarlı veri API'si providing public data such as locations, prayer times, etc.
  name: VeriApi.Pro API
  slug: veriapipro-api
- baseURL: https://api.veriapi.pro
  baseurl_source: declared
  description: Türkiye için tek anahtarlı veri API'si.
  name: VeriApi.Pro API
  slug: veriapi-pro-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/veriapi-pro/rules/veriapi-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/veriapi-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/veriapi-pro/json-ld/veriapi-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veriapi-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/veriapi-pro/vocabulary/veriapi-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veriapi-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/veriapi-pro/data-model/veriapi-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veriapi-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/veriapi-pro/errors/veriapi-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veriapi-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veriapi-pro/conformance/veriapi-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veriapi-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veriapi-pro/llms/veriapi-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veriapi-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/veriapi-pro/hosts/veriapi-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veriapi-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/veriapi-pro/vendors/veriapi-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veriapi-pro-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://veriapi.pro/webhook
- group: auth
  href: https://artifacts.apis.io/veriapi-pro/security/veriapi-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veriapi-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veriapi.pro
- group: docs
  title: ''
  type: Documentation
  url: https://veriapi.pro/dokumantasyon
- group: docs
  title: ''
  type: APIReference
  url: https://veriapi.pro/dokumantasyon
- group: commercial
  title: ''
  type: Pricing
  url: https://veriapi.pro/fiyatlar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veriapi.pro/kosullar
- group: operate
  title: ''
  type: Support
  url: https://veriapi.pro/iletisim
- group: company
  title: ''
  type: Blog
  url: https://veriapi.pro/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veriapipro
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/veriapi
created: '2026-12-16'
description: VeriApi.Pro provides a single-key data API for Turkey, offering a wide range of public data such as currency exchange rates, gold prices, prayer times, weather, earthquake information, and on‑duty pharmacy locations. The service includes ready‑to‑use widgets and a WordPress plugin for code‑free integration, with a free tier and paid plans for higher request volumes. It targets developers needing reliable Turkish public data through a unified RESTful interface.
image: https://veriapi.pro/static/img/og/varsayilan.png?v=c3e62f86da
json_schemas:
- name: DeasciifyBody
  property_count: 2
  slug: veriapi-pro-deasciify-body
- name: FoodIn
  property_count: 14
  slug: veriapi-pro-food-in
- name: InvoiceBody
  property_count: 2
  slug: veriapi-pro-invoice-body
- name: QRBatch
  property_count: 2
  slug: veriapi-pro-qrbatch
- name: QRIn
  property_count: 13
  slug: veriapi-pro-qrin
- name: SortBody
  property_count: 3
  slug: veriapi-pro-sort-body
jsonld:
- class_count: 17
  name: Veriapi Pro Context
  property_count: 54
  slug: veriapi-pro-context
layout: provider
modified: '2026-12-16'
name: VeriApi.Pro
nav: Providers
network: true
overview: 'VeriApi.Pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company.


  The VeriApi.Pro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VeriApi.Pro''s developer surface includes documentation, API reference, pricing, support, engineering blog, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: VeriApi.Pro API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 4
  slug: veriapi-pro-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 49.4
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: VeriApi.Pro Domain Security
  slug: veriapi-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veriapi-pro
tags:
- Company
website: https://veriapi.pro
---
