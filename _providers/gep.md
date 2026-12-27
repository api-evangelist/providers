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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api-leoeu.gep.com
  baseurl_source: declared
  description: The Leo Gr Domaingateway Api API from GEP — 1 operation(s) for leo gr domaingateway api.
  name: GEP Leo Gr Domaingateway API
  phrasing_intents:
  - id: get_leo_gr_domaingateway_api_api_v1_v1id
    intent: Get a goods receipt
    question: Can I read a goods receipt by its ID?
  - id: post_leo_gr_domaingateway_api_api_v1_v1id
    intent: Delete a goods receipt
    question: How do I delete a goods receipt in QUANTUM?
  phrasing_ops: 2
  slug: gep-leo-gr-domaingateway-api-api
- baseURL: https://api-leoeu.gep.com
  baseurl_source: declared
  description: The Leo Order Aggregator Api API from GEP — 2 operation(s) for leo order aggregator api.
  name: GEP Leo Order Aggregator API
  phrasing_intents:
  - id: get_leo_order_aggregator_api_api_v1_OrderAggregation_v1
    intent: List aggregated order aggregations
    question: Which aggregated order aggregations exist in Leo?
  - id: get_leo_order_aggregator_api_api_v1_OrderAggregation_v1_GetOrderByDocumentNumber
    intent: Find an aggregated order aggregation by document number
    question: How do I find an aggregated order aggregation using its document number?
  phrasing_ops: 2
  slug: gep-leo-order-aggregator-api-api
- baseURL: https://api-leoeu.gep.com
  baseurl_source: declared
  description: The Leo Sc Aggregator Api API from GEP — 1 operation(s) for leo sc aggregator api.
  name: GEP Leo Sc Aggregator API
  phrasing_intents:
  - id: get_leo_sc_aggregator_api_api_v1_SCAggregator_GetServiceConfirmation
    intent: Get a service confirmation
    question: Can I fetch the service confirmation for a document?
  phrasing_ops: 1
  slug: gep-leo-sc-aggregator-api-api
- baseURL: https://api-leoeu.gep.com
  baseurl_source: declared
  description: The Token API from GEP — 1 operation(s) for token.
  name: GEP Token API
  phrasing_intents:
  - id: get_token_gep
    intent: Get the GEP token
    question: What is my GEP token?
  phrasing_ops: 1
  slug: gep-token-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/gep/capabilities/gep-capability-edges.yml
  title: GEP Business Capability Map
  type: CapabilityMap
  url: capabilities/gep-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gep/rules/gep-rules.yml
  title: ''
  type: Spectral
  url: rules/gep-rules.yml
- group: design
  href: https://artifacts.apis.io/gep/json-ld/gep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gep-context.jsonld
- group: design
  href: https://artifacts.apis.io/gep/vocabulary/gep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gep-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gep/data-model/gep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gep-data-model.yml
- group: design
  href: https://artifacts.apis.io/gep/conformance/gep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gep-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gep/llms/gep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gep-llms.txt
- group: other
  href: https://artifacts.apis.io/gep/hosts/gep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gep-hosts.yml
- group: other
  href: https://artifacts.apis.io/gep/vendors/gep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gep-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gep.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gep.com/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.gep.com/company/news
- group: start
  title: ''
  type: Login
  url: https://www.gep.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.gep.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.gep.com/blog/mind/nft-basics
- group: auth
  href: https://artifacts.apis.io/gep/security/gep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gep.com
- group: commercial
  href: https://artifacts.apis.io/gep/terms/gep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gep/privacy/gep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gep/eligibility/gep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gep/ai-preferences/gep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gep/data-license/gep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gep-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://partner.gep.com/mcp
  - status: 200
    url: https://www.gep.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: GEP provides AI‑powered procurement and supply chain software, offering solutions such as quantum intelligence, e‑invoicing, strategic consulting, and managed services. The company emphasizes sustainability, diversity, and innovation across global markets, serving clients with end‑to‑end source‑to‑pay suites and advanced analytics. GEP’s platform integrates AI to optimize spend, risk, and supplier management, supporting enterprises worldwide.
json_schemas:
- name: GetLeoGrDomaingatewayApiApiV1V1IdResponse
  property_count: 7
  slug: gep-get-leo-gr-domaingateway-api-api-v1-v1-id-response
- name: GetLeoOrderAggregatorApiApiV1OrderaggregationV1Getorderbydoc
  property_count: 4
  slug: gep-get-leo-order-aggregator-api-api-v1-orderaggregation-v1-getorderbydoc
- name: GetLeoOrderAggregatorApiApiV1OrderaggregationV1Response
  property_count: 4
  slug: gep-get-leo-order-aggregator-api-api-v1-orderaggregation-v1-response
- name: PostLeoGrDomaingatewayApiApiV1V1IdRequest
  property_count: 7
  slug: gep-post-leo-gr-domaingateway-api-api-v1-v1-id-request
- name: PostLeoGrDomaingatewayApiApiV1V1IdResponse
  property_count: 4
  slug: gep-post-leo-gr-domaingateway-api-api-v1-v1-id-response
jsonld:
- class_count: 5
  name: Gep Context
  property_count: 18
  slug: gep-context
layout: provider
modified: '2026-10-13'
name: GEP
nav: Providers
network: true
overview: 'GEP is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Leo Gr Domaingateway API, Leo Order Aggregator API, Leo Sc Aggregator API, and 1 more. Tagged areas include Company, Procurement, Supply Chain, Artificial Intelligence, and Software-as-a-Service.


  The GEP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GEP''s developer surface includes engineering blog and 21 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: GEP API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: gep-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 2.3
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 26.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gep/gep-2026-11-03T132636.png
security:
- kind: domain-security
  name: GEP Domain Security
  slug: gep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gep
tags:
- Company
- Procurement
- Supply Chain
- Artificial Intelligence
- Software-as-a-Service
website: https://www.gep.com
---
