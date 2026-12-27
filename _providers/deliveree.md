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
api_count: 2
apis:
- description: API documentation is available at the developer portal but no machine‑readable contract (OpenAPI, AsyncAPI, GraphQL, gRPC, WSDL) could be found.
  name: Deliveree API
  slug: deliveree-api-2
- baseURL: https://api.deliveree.com
  baseurl_source: declared
  description: Deliveree API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Deliveree API
  slug: deliveree-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/deliveree/rules/deliveree-rules.yml
  title: ''
  type: Spectral
  url: rules/deliveree-rules.yml
- group: design
  href: https://artifacts.apis.io/deliveree/json-ld/deliveree-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deliveree-context.jsonld
- group: design
  href: https://artifacts.apis.io/deliveree/vocabulary/deliveree-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deliveree-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deliveree/data-model/deliveree-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deliveree-data-model.yml
- group: design
  href: https://artifacts.apis.io/deliveree/conformance/deliveree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deliveree-conformance.yml
- group: other
  href: https://artifacts.apis.io/deliveree/hosts/deliveree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deliveree-hosts.yml
- group: other
  href: https://artifacts.apis.io/deliveree/vendors/deliveree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deliveree-vendors.yml
- group: build
  href: https://artifacts.apis.io/deliveree/packages/deliveree-packages.yml
  title: ''
  type: SDKs
  url: packages/deliveree-packages.yml
- group: build
  href: https://artifacts.apis.io/deliveree/packages/deliveree-packages.yml
  title: ''
  type: Packages
  url: packages/deliveree-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.deliveree.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deliveree
- group: auth
  href: https://artifacts.apis.io/deliveree/security/deliveree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deliveree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deliveree.com/
coverage:
  checked: '2026-11-30'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://developers.deliveree.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Deliveree is an on‑demand trucking and cargo logistics platform that connects businesses and individual customers with professional drivers and a fleet of vehicles through a mobile or web app. It operates in Indonesia, Thailand and the Philippines and offers services such as full‑truckload (FTL), less‑than‑truckload (LTL), same‑day delivery, intercity cargo and sea‑freight, with real‑time tracking and digital proof of delivery.
image: https://www.deliveree.com/uploads/2026/09/deliveree-homepage-og.jpg
json_schemas:
- name: GetPublicApiVersionResponse
  property_count: 3
  slug: deliveree-get-public-api-version-response
- name: PostPublicApiV10DeliveriesRequest
  property_count: 17
  slug: deliveree-post-public-api-v10-deliveries-request
- name: PostPublicApiV10DeliveriesResponse
  property_count: 1
  slug: deliveree-post-public-api-v10-deliveries-response
jsonld:
- class_count: 3
  name: Deliveree Context
  property_count: 21
  slug: deliveree-context
layout: provider
modified: '2026-11-30'
name: Deliveree
nav: Providers
network: true
overview: 'Deliveree is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Trucking, Cargo Logistics, On-Demand Delivery, Southeast Asia, and Mobile App.


  The Deliveree catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Deliveree''s developer surface includes documentation and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Deliveree API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: deliveree-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 18.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deliveree Domain Security
  slug: deliveree-domain-security
  summary_line: TLSv1.3
slug: deliveree
tags:
- Trucking
- Cargo Logistics
- On-Demand Delivery
- Southeast Asia
- Mobile App
website: https://www.deliveree.com/
---
