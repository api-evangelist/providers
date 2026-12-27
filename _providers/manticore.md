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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Manticore Search Agentic Access
  operation_count: 10
  slug: manticore-agentic-access
  summary_line: 10 operations · 9 acting
api_count: 2
apis:
- baseURL: http://127.0.0.1:9308/
  baseurl_source: declared
  description: Operations regarding adding, updating or deleting documents
  name: Manticore Search Index API
  slug: manticore-index-api
- baseURL: http://127.0.0.1:9308/
  baseurl_source: declared
  description: Operations about performing searches over tables
  name: Manticore Search API
  slug: manticore-search-api
- baseURL: http://127.0.0.1:9308/
  baseurl_source: declared
  description: The utils API from Manticore Search — 1 operation(s) for utils.
  name: Manticore Search Utils API
  slug: manticore-utils-api
artifact_total: 68
collections:
- collection_type: open
  name: Manticore Search Client Index API
  slug: open-manticore-index-api
- collection_type: open
  name: Manticore Client Index Search API
  slug: open-manticore-search-api
- collection_type: open
  name: Manticore Search Client Index utils API
  slug: open-manticore-utils-api
common:
- group: agent
  href: https://artifacts.apis.io/manticore/agentic-access/manticore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manticore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/manticore/security/manticore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manticore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manticoresearch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://manual.manticoresearch.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/manticoresoftware
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manticore-software
- group: company
  title: ''
  type: Blog
  url: https://manticoresearch.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://manticoresearch.com/services/
- group: other
  title: ''
  type: X
  url: https://twitter.com/manticoresearch
- group: commercial
  href: https://artifacts.apis.io/manticore/plans/manticore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manticore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/manticore/rate-limits/manticore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manticore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manticore/finops/manticore-finops.yml
  title: ''
  type: FinOps
  url: finops/manticore-finops.yml
created: '2026-06-13'
description: Open-source search engine with a REST API compatible with Elasticsearch and MySQL protocols for full-text search, filtering, aggregations, and AI vector search. Manticore Search is a high-performance alternative to Elasticsearch, offering up to 2.83x faster big data search and 10.09x faster log analytics, running efficiently on minimal resources.
examples:
- key_count: 6
  name: Autocomplete
  slug: autocomplete
- key_count: 5
  name: Bulk
  slug: bulk
- key_count: 6
  name: Delete
  slug: delete
- key_count: 6
  name: Insert
  slug: insert
- key_count: 5
  name: Partial_Replace
  slug: partial_replace
- key_count: 5
  name: Percolate
  slug: percolate
- key_count: 6
  name: Replace
  slug: replace
- key_count: 6
  name: Search
  slug: search
- key_count: 6
  name: Sql
  slug: sql
- key_count: 6
  name: Update
  slug: update
finops:
- has_sources: false
  method: generated
  name: Manticore Search Finops
  primary_unit: ''
  service_category: ''
  slug: manticore-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manticore.png
json_schemas:
- name: _match
  property_count: 3
  slug: _match
- name: aggComposite
  property_count: 2
  slug: aggComposite
- name: aggCompositeSource
  property_count: 1
  slug: aggCompositeSource
- name: aggCompositeTerm
  property_count: 1
  slug: aggCompositeTerm
- name: aggDateHistogram
  property_count: 4
  slug: aggDateHistogram
- name: aggHistogram
  property_count: 4
  slug: aggHistogram
- name: aggTerms
  property_count: 2
  slug: aggTerms
- name: aggregation
  property_count: 4
  slug: aggregation
- name: autocompleteRequest
  property_count: 3
  slug: autocompleteRequest
- name: boolFilter
  property_count: 3
  slug: boolFilter
- name: bulkResponse
  property_count: 5
  slug: bulkResponse
- name: deleteDocumentRequest
  property_count: 4
  slug: deleteDocumentRequest
- name: deleteResponse
  property_count: 5
  slug: deleteResponse
- name: errorResponse
  property_count: 2
  slug: errorResponse
- name: fulltextFilter
  property_count: 4
  slug: fulltextFilter
- name: geoDistance
  property_count: 4
  slug: geoDistance
- name: highlight
  property_count: 18
  slug: highlight
- name: highlightFieldOption
  property_count: 5
  slug: highlightFieldOption
- name: highlightFields
  property_count: 0
  slug: highlightFields
- name: hitsHits
  property_count: 8
  slug: hitsHits
- name: insertDocumentRequest
  property_count: 4
  slug: insertDocumentRequest
- name: join
  property_count: 4
  slug: join
- name: joinCond
  property_count: 4
  slug: joinCond
- name: joinOn
  property_count: 3
  slug: joinOn
- name: knn
  property_count: 7
  slug: knn
- name: match_all
  property_count: 1
  slug: match_all
- name: percolateRequest
  property_count: 1
  slug: percolateRequest
- name: queryFilter
  property_count: 5
  slug: queryFilter
- name: queryFilterAlias1
  property_count: 0
  slug: queryFilterAlias1
- name: queryFilterAlias2
  property_count: 0
  slug: queryFilterAlias2
- name: range
  property_count: 4
  slug: range
- name: replaceDocumentRequest
  property_count: 1
  slug: replaceDocumentRequest
- name: responseError
  property_count: 0
  slug: responseError
- name: responseErrorDetails
  property_count: 3
  slug: responseErrorDetails
- name: responseErrorText
  property_count: 0
  slug: responseErrorText
- name: searchQuery
  property_count: 1
  slug: searchQuery
- name: searchRequest
  property_count: 15
  slug: searchRequest
- name: searchResponse
  property_count: 7
  slug: searchResponse
- name: sourceRules
  property_count: 2
  slug: sourceRules
- name: sqlObjResponse
  property_count: 3
  slug: sqlObjResponse
- name: sqlRawResponse
  property_count: 0
  slug: sqlRawResponse
- name: sqlResponse
  property_count: 0
  slug: sqlResponse
- name: successResponse
  property_count: 6
  slug: successResponse
- name: updateDocumentRequest
  property_count: 5
  slug: updateDocumentRequest
- name: updateResponse
  property_count: 4
  slug: updateResponse
jsonld:
- class_count: 5
  name: Manticore Context
  property_count: 0
  slug: manticore
layout: provider
modified: '2026-09-16'
name: Manticore Search
nav: Providers
network: true
overview: 'Manticore Search publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Index API, Utils API, and 1 more. Tagged areas include Search, Full-Text Search, Vector Search, Elasticsearch Compatible, and Open Source.


  The Manticore Search catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Manticore Search''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Manticore Search Plans Pricing
  plan_count: 3
  slug: manticore-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Manticore Search Rate Limits
  slug: manticore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Manticore Search — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: manticore-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 28.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 60.7
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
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
    score: 38.9
screenshot: https://apis.io/screenshots/manticore/manticore-2026-06-20T184929.png
security:
- kind: domain-security
  name: Manticore Search Domain Security
  slug: manticore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: manticore
tags:
- Search
- Full-Text Search
- Vector Search
- Elasticsearch Compatible
- Open Source
- Database
website: https://manticoresearch.com/
---
