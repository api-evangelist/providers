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
api_count: 3
apis:
- description: REST API for Broker Genius providing customs brokerage automation
  name: Broker Genius API
  slug: broker-genius-api
- baseURL: https://api.brokergenius.ai
  baseurl_source: declared
  description: The Brokergenius API API from Brokergenius — 1 operation(s) for brokergenius api.
  name: Brokergenius Brokergenius API
  slug: brokergenius-brokergenius-api-api
- baseURL: https://api.brokergenius.ai
  baseurl_source: declared
  description: The Classify API from Brokergenius — 1 operation(s) for classify.
  name: Brokergenius Classify API
  slug: brokergenius-classify-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/brokergenius/plans/brokergenius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brokergenius-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brokergenius/rules/brokergenius-rules.yml
  title: ''
  type: Spectral
  url: rules/brokergenius-rules.yml
- group: design
  href: https://artifacts.apis.io/brokergenius/json-ld/brokergenius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brokergenius-context.jsonld
- group: design
  href: https://artifacts.apis.io/brokergenius/vocabulary/brokergenius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brokergenius-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brokergenius/data-model/brokergenius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brokergenius-data-model.yml
- group: design
  href: https://artifacts.apis.io/brokergenius/conformance/brokergenius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brokergenius-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brokergenius/well-known/brokergenius-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brokergenius-well-known.yml
- group: other
  href: https://artifacts.apis.io/brokergenius/hosts/brokergenius-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brokergenius-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://brokergenius.ai/login
- group: auth
  href: https://artifacts.apis.io/brokergenius/security/brokergenius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brokergenius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brokergenius.ai
- group: docs
  title: ''
  type: Documentation
  url: https://brokergenius.ai/developer
- group: docs
  title: ''
  type: APIReference
  url: https://brokergenius.ai/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://brokergenius.ai/join
- group: operate
  title: ''
  type: Support
  url: https://brokergenius.ai/support
- group: company
  title: ''
  type: Blog
  url: https://brokergenius.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://brokergenius.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brokergenius.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brokergenius.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/brokergenius/terms/brokergenius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brokergenius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brokergenius/privacy/brokergenius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brokergenius-privacy-policy.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://brokergenius.ai
  - status: 403
    url: https://equityzen.com/company/brokergenius
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Broker Genius provides AI‑powered customs brokerage automation for brokers, freight forwarders, and trade teams. The platform reads invoices, classifies line items, assigns HS codes, and generates ASYCUDA‑compatible declarations, reducing manual entry time by up to 80%. Built in Anguilla, it offers a web portal, REST API, and webhooks to integrate with existing TMS and ERP systems, with a free trial and no credit‑card required.
image: https://brokergenius.ai/wp-content/uploads/2025/07/Blue-Orange-Green-Lined-Illustration-Social-Media-Policy-Presentation-2.jpg
json_schemas:
- name: PostApiApiidRequest
  property_count: 1
  slug: brokergenius-post-api-apiid-request
- name: PostApiApiidResponse
  property_count: 4
  slug: brokergenius-post-api-apiid-response
jsonld:
- class_count: 2
  name: Brokergenius Context
  property_count: 4
  slug: brokergenius-context
layout: provider
modified: '2026-10-06'
name: Brokergenius
nav: Providers
network: true
overview: 'Brokergenius is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Brokergenius API, Classify API, and 1 more. Tagged areas include Customs, Artificial Intelligence, Automation, Brokerage, and Logistics.


  The Brokergenius catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brokergenius'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Brokergenius Plans Pricing
  plan_count: 5
  slug: brokergenius-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Brokergenius API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: brokergenius-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brokergenius/brokergenius-2026-11-03T122654.png
security:
- kind: domain-security
  name: Brokergenius Domain Security
  slug: brokergenius-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brokergenius
tags:
- Customs
- Artificial Intelligence
- Automation
- Brokerage
- Logistics
website: https://brokergenius.ai
---
