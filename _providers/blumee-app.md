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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Blumee Agentic Access
  operation_count: 7
  slug: blumee-app-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.blumee.app
  baseurl_source: declared
  conformant_ops: 4
  description: Browse and filter the offers.
  name: Blumee Catalog API
  slug: blumee-app-catalog-api
- baseURL: https://api.blumee.app
  baseurl_source: declared
  description: Find offers by meaning or by photo. Budgeted.
  name: Blumee Search API
  slug: blumee-app-search-api
- baseURL: https://api.blumee.app
  baseurl_source: declared
  conformant_ops: 1
  description: Liveness.
  name: Blumee Service API
  slug: blumee-app-service-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/blumee-app/agentic-access/blumee-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blumee-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blumee-app/rules/blumee-app-rules.yml
  title: ''
  type: Spectral
  url: rules/blumee-app-rules.yml
- group: design
  href: https://artifacts.apis.io/blumee-app/json-ld/blumee-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blumee-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/blumee-app/vocabulary/blumee-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blumee-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blumee-app/data-model/blumee-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blumee-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/blumee-app/errors/blumee-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blumee-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blumee-app/conformance/blumee-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blumee-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blumee-app/llms/blumee-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blumee-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/blumee-app/well-known/blumee-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blumee-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/blumee-app/hosts/blumee-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blumee-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/blumee-app/vendors/blumee-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blumee-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blumee-app/security/blumee-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blumee-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blumee.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://blumee.app/.well-known/agent-skills/index.json
created: '2026-11-02'
description: Blumee is an online flower delivery service that lets users find and compare bouquets and potted plants from vetted partner florists, order via photo, voice, or description, and be directed to the shop. The platform operates in Germany and offers apps for iOS and Android, with a focus on quality and convenience for sending flowers.
json_schemas:
- name: CatalogFacets
  property_count: 6
  slug: blumee-app-catalog-facets
- name: CatalogStats
  property_count: 8
  slug: blumee-app-catalog-stats
- name: Health
  property_count: 6
  slug: blumee-app-health
- name: PhotoSearchResponse
  property_count: 7
  slug: blumee-app-photo-search-response
- name: ProductDetail
  property_count: 23
  slug: blumee-app-product-detail
- name: TextSearchRequest
  property_count: 4
  slug: blumee-app-text-search-request
- name: TextSearchResponse
  property_count: 5
  slug: blumee-app-text-search-response
jsonld:
- class_count: 22
  name: Blumee App Context
  property_count: 89
  slug: blumee-app-context
layout: provider
modified: '2026-11-02'
name: Blumee
nav: Providers
network: true
overview: 'Blumee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Catalog API, Search API, and Service API. Tagged areas include Flower Delivery, E-Commerce, Germany, Mobile App, and Online Shopping.


  The Blumee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Blumee API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: blumee-app-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 6.3
    discoverability: 80.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Blumee Domain Security
  slug: blumee-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blumee-app
tags:
- Flower Delivery
- E-Commerce
- Germany
- Mobile App
- Online Shopping
website: https://blumee.app/
---
