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
    consent_identity: signal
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'iAsig API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iAsig API
  slug: iasig-md-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/iasig-md/capabilities/iasig-md-capability-edges.yml
  title: iAsig Business Capability Map
  type: CapabilityMap
  url: capabilities/iasig-md-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/iasig-md/rules/iasig-md-rules.yml
  title: ''
  type: Spectral
  url: rules/iasig-md-rules.yml
- group: design
  href: https://artifacts.apis.io/iasig-md/json-ld/iasig-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iasig-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/iasig-md/vocabulary/iasig-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iasig-md-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iasig-md/data-model/iasig-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iasig-md-data-model.yml
- group: design
  href: https://artifacts.apis.io/iasig-md/conformance/iasig-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iasig-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iasig-md/llms/iasig-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iasig-md-llms.txt
- group: other
  href: https://artifacts.apis.io/iasig-md/hosts/iasig-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iasig-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/iasig-md/vendors/iasig-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iasig-md-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://iasig.md/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iAsig
- group: auth
  href: https://artifacts.apis.io/iasig-md/security/iasig-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iasig-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iasig.md/
created: '2026-11-11'
description: iAsig is an online insurance comparison platform operating in the Republic of Moldova. It allows users to compare offers from all local insurers for vehicle, health, travel, and property insurance, purchase policies online, and receive the insurance document within minutes. The service supports Romanian, English, and Russian languages and provides a mobile app for iOS and Android. iAsig aims to simplify the insurance buying process for Moldovan consumers.
image: https://iasig.md/assets/images/d51e79af52a523d8d635c95e15209cbd7f08ff53-1000x563.png
json_schemas:
- name: PostV1ConfirmOrderRequest
  property_count: 8
  slug: iasig-md-post-v1-confirm-order-request
- name: PostV1CreateOrderRequest
  property_count: 22
  slug: iasig-md-post-v1-create-order-request
- name: PostV1CreateOrderResponse
  property_count: 13
  slug: iasig-md-post-v1-create-order-response
- name: PostV1GetOffersRequest
  property_count: 24
  slug: iasig-md-post-v1-get-offers-request
- name: PostV1GetOffersResponse
  property_count: 25
  slug: iasig-md-post-v1-get-offers-response
- name: PostV1GetOrderResponse
  property_count: 7
  slug: iasig-md-post-v1-get-order-response
jsonld:
- class_count: 11
  name: Iasig Md Context
  property_count: 85
  slug: iasig-md-context
layout: provider
modified: '2026-11-11'
name: iAsig
nav: Providers
network: true
overview: 'iAsig is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Moldova, Comparison, Online, and I Asig.


  The iAsig catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iAsig''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: iAsig API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: iasig-md-rules
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 16.6
      score: 6.2
      weight: 0.15
    base: 16.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - moldova
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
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
    regime: Insurance
    regime_id: insurance
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iasig-md/iasig-md-2026-12-08T215728.png
security:
- kind: domain-security
  name: iAsig Domain Security
  slug: iasig-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iasig-md
tags:
- Insurance
- Moldova
- Comparison
- Online
- I Asig
website: https://iasig.md/
---
