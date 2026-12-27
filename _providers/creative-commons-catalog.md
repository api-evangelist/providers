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
    pagination_ratio: false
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Search among openly licensed and public domain works
  name: Creative Commons Catalog
  slug: creative-commons-catalog
- description: Creative Commons Catalog API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Creative Commons Catalog API
  slug: creative-commons-catalog-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/creative-commons-catalog/rules/creative-commons-catalog-rules.yml
  title: ''
  type: Spectral
  url: rules/creative-commons-catalog-rules.yml
- group: design
  href: https://artifacts.apis.io/creative-commons-catalog/json-ld/creative-commons-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creative-commons-catalog-context.jsonld
- group: design
  href: https://artifacts.apis.io/creative-commons-catalog/vocabulary/creative-commons-catalog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creative-commons-catalog-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/creative-commons-catalog/data-model/creative-commons-catalog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creative-commons-catalog-data-model.yml
- group: design
  href: https://artifacts.apis.io/creative-commons-catalog/conformance/creative-commons-catalog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creative-commons-catalog-conformance.yml
- group: other
  href: https://artifacts.apis.io/creative-commons-catalog/hosts/creative-commons-catalog-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/creative-commons-catalog-hosts.yml
- group: other
  href: https://artifacts.apis.io/creative-commons-catalog/vendors/creative-commons-catalog-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/creative-commons-catalog-vendors.yml
- group: auth
  href: https://artifacts.apis.io/creative-commons-catalog/security/creative-commons-catalog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creative-commons-catalog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.creativecommons.engineering/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Openverse, a brand of Creative Commons, operates a search engine for openly‑licensed media and offers a free API that gives developers programmatic access to public‑domain digital media. The API lets applications search and retrieve images, audio, and other openly‑licensed works for integration into their products. Access is provided to both anonymous and registered users under rate‑limit policies.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/creative-commons-catalog.png
json_schemas:
- name: GetV1AudioResponse
  property_count: 6
  slug: creative-commons-catalog-get-v1-audio-response
- name: GetV1ImagesIdentifierResponse
  property_count: 25
  slug: creative-commons-catalog-get-v1-images-identifier-response
- name: PostV1AudioIdentifierReportRequest
  property_count: 3
  slug: creative-commons-catalog-post-v1-audio-identifier-report-request
- name: PostV1AuthTokensRegisterRequest2
  property_count: 3
  slug: creative-commons-catalog-post-v1-auth-tokens-register-request2
- name: PostV1AuthTokensTokenRequest
  property_count: 3
  slug: creative-commons-catalog-post-v1-auth-tokens-token-request
- name: PostV1ImagesIdentifierReportRequest
  property_count: 3
  slug: creative-commons-catalog-post-v1-images-identifier-report-request
jsonld:
- class_count: 21
  name: Creative Commons Catalog Context
  property_count: 48
  slug: creative-commons-catalog-context
layout: provider
modified: '2026-05-28'
name: Creative Commons Catalog
nav: Providers
network: true
overview: 'Creative Commons Catalog is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source Projects, Public APIs, Media Search, Open Data, and Creative Commons.


  The Creative Commons Catalog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Creative Commons Catalog API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: creative-commons-catalog-rules
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/creative-commons-catalog/creative-commons-catalog-2026-06-20T175218.png
security:
- kind: domain-security
  name: Creative Commons Catalog Domain Security
  slug: creative-commons-catalog-domain-security
  summary_line: TLSv1.2 · DMARC
slug: creative-commons-catalog
tags:
- Open Source Projects
- Public APIs
- Media Search
- Open Data
- Creative Commons
- Digital Commons
- Audio
website: https://api.creativecommons.engineering/
---
