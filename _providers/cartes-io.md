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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Create maps and markers for anything
  name: Cartes.io
  slug: cartesio
- description: Cartes.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Cartes.io API
  slug: cartes-io-api
artifact_total: 11
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cartes.io/
- group: design
  href: https://artifacts.apis.io/cartes-io/rules/cartes-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cartes-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cartes-io/json-ld/cartes-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cartes-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cartes-io/vocabulary/cartes-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cartes-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cartes-io/data-model/cartes-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cartes-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cartes-io/conformance/cartes-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cartes-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cartes-io/hosts/cartes-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cartes-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartes-io/vendors/cartes-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cartes-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cartes-io/packages/cartes-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cartes-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cartes-io/packages/cartes-io-packages.yml
  title: ''
  type: Packages
  url: packages/cartes-io-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/1513231-878108cf-8607-4f3f-b4ca-a765aa88373a?action=collection%2Ffork&collection-url=entityId%3D1513231-878108cf-8607-4f3f-b4ca-a765aa88373a%26entityType%3Dcollection%26workspaceId%3Dcd5491f6-b311-4c12-b4a6-a2de8280cb58
- group: auth
  href: https://artifacts.apis.io/cartes-io/security/cartes-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartes-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.cartes.io
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-21'
  detail: Documentation at https://docs.cartes.io/developers/api/ provides HTML only with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://docs.cartes.io/developers/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Cartes.io is a platform that lets you create free anonymous or public live and realtime maps without even having to sign up. It provides an API to generate maps and markers for any location, supporting JSON responses and easy integration into web and mobile applications. The service offers flexible usage for developers to embed interactive maps, manage markers, and customize map data, all through a simple HTTP API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cartes-io.png
json_schemas:
- name: GetApiMapsMapuuidResponse
  property_count: 10
  slug: cartes-io-get-api-maps-mapuuid-response
- name: PostApiMapsMapuuidMarkersBulkRequest
  property_count: 10
  slug: cartes-io-post-api-maps-mapuuid-markers-bulk-request
- name: PostApiMapsMapuuidMarkersMarkeridLocationsRequest
  property_count: 8
  slug: cartes-io-post-api-maps-mapuuid-markers-markerid-locations-request
- name: PostApiMapsMapuuidMarkersRequest
  property_count: 12
  slug: cartes-io-post-api-maps-mapuuid-markers-request
- name: PostApiMapsRequest
  property_count: 5
  slug: cartes-io-post-api-maps-request
- name: PutApiMapsMapuuidRequest
  property_count: 4
  slug: cartes-io-put-api-maps-mapuuid-request
jsonld:
- class_count: 10
  name: Cartes Io Context
  property_count: 26
  slug: cartes-io-context
layout: provider
modified: '2026-05-28'
name: Cartes.io
nav: Providers
network: true
overview: 'Cartes.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Geocoding and Public APIs.


  The Cartes.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cartes.io''s developer surface includes documentation and 13 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Cartes.io API Rules
  rule_count: 36
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 3
  slug: cartes-io-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 18.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.3
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cartes-io/cartes-io-2026-06-20T174021.png
security:
- kind: domain-security
  name: Cartes.io Domain Security
  slug: cartes-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cartes-io
tags:
- Geocoding
- Public APIs
website: https://docs.cartes.io
---
