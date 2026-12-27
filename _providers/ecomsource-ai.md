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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ecomsource.ai Agentic Access
  operation_count: 3
  slug: ecomsource-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.ecomsource.ai/api/v1
  baseurl_source: declared
  description: The Pricing & Offers API from Ecomsource.ai, for pricing & offers.
  name: Ecomsource.ai Pricing & Offers API
  slug: ecomsource-ai-pricing-offers-api
- baseURL: https://api.ecomsource.ai/api/v1
  baseurl_source: declared
  description: The Product Search API from Ecomsource.ai, for product search.
  name: Ecomsource.ai Product Search API
  slug: ecomsource-ai-product-search-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/ecomsource-ai/agentic-access/ecomsource-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecomsource-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ecomsource-ai/rules/ecomsource-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ecomsource-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ecomsource-ai/json-ld/ecomsource-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecomsource-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecomsource-ai/vocabulary/ecomsource-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecomsource-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ecomsource-ai/data-model/ecomsource-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecomsource-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecomsource-ai/errors/ecomsource-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecomsource-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecomsource-ai/conformance/ecomsource-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecomsource-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecomsource-ai/llms/ecomsource-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecomsource-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ecomsource-ai/hosts/ecomsource-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecomsource-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecomsource-ai/vendors/ecomsource-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecomsource-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ecomsource-ai/security/ecomsource-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecomsource-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecomsource.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ecomsource.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ecomsource.ai/pricing
created: '2026-12-04'
description: Ecomsource.ai provides barcode and product data lookup APIs covering over 1.6 billion items across UPC, EAN, GTIN, ISBN and ASIN. It offers free and paid plans for Amazon sellers, prep centers, 3PLs, catalog teams and developers, delivering product records, Amazon listings, pricing, sales rank and restriction checks via web tools, a Chrome extension, CSV uploads and REST API endpoints.
json_schemas:
- name: OffersResponse
  property_count: 2
  slug: ecomsource-ai-offers-response
- name: ProductData
  property_count: 9
  slug: ecomsource-ai-product-data
- name: ProductResponse
  property_count: 3
  slug: ecomsource-ai-product-response
jsonld:
- class_count: 3
  name: Ecomsource Ai Context
  property_count: 12
  slug: ecomsource-ai-context
layout: provider
modified: '2026-12-04'
name: Ecomsource.ai
nav: Providers
network: true
overview: 'Ecomsource.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Pricing & Offers API and Product Search API. Tagged areas include Company, Barcodes, Product Data, and Amazon.


  The Ecomsource.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ecomsource.ai''s developer surface includes documentation, pricing, and 12 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Ecomsource.ai API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: ecomsource-ai-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Ecomsource.ai Domain Security
  slug: ecomsource-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ecomsource-ai
tags:
- Company
- Barcodes
- Product Data
- Amazon
website: https://www.ecomsource.ai/
---
