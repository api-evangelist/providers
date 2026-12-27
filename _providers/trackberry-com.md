---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://trackberry.com
  baseurl_source: declared
  description: Trackberry API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Trackberry API
  slug: trackberry-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Trackberry Com Webhooks
  slug: trackberry-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/trackberry-com/plans/trackberry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackberry-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackberry-com/rules/trackberry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trackberry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trackberry-com/json-ld/trackberry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackberry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackberry-com/vocabulary/trackberry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackberry-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trackberry-com/asyncapi/trackberry-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trackberry-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trackberry-com/data-model/trackberry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackberry-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trackberry-com/changelog/trackberry-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trackberry-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/trackberry-com/conformance/trackberry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackberry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trackberry-com/llms/trackberry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackberry-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trackberry-com/well-known/trackberry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trackberry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trackberry-com/hosts/trackberry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackberry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trackberry-com/vendors/trackberry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trackberry-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://trackberry.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://trackberry.com/learn/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://trackberry.com/learn/docs/getting-started/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://trackberry.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trackberry
- group: auth
  href: https://artifacts.apis.io/trackberry-com/security/trackberry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackberry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackberry.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://trackberry.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trackberry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trackberry.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://trackberry.com/support
- group: company
  title: ''
  type: About
  url: https://trackberry.com/about
- group: operate
  title: ''
  type: Roadmap
  url: https://trackberry.com/roadmap
- group: operate
  title: ''
  type: Changelog
  url: https://trackberry.com/changelog
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation pages are public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is published.
  evidence:
  - status: 200
    url: https://trackberry.com/learn/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Trackberry provides a cloud‑based shipment visibility platform tailored for fresh produce importers. By copying shipping emails and documents to Trackberry, users get real‑time container tracking, automated free‑time calculations, and a unified view of all logistics data without installing software. The service integrates with carrier AIS feeds, supports over 470 carriers, and offers role‑based access, encrypted storage, and compliance with data‑processing agreements. Trackberry aims to reduce manual data entry and improve supply‑chain efficiency for importers worldwide.
image: https://trackberry.com/social/home.png
json_schemas:
- name: GetApiV1DocumentsDoc301FileResponse
  property_count: 5
  slug: trackberry-com-get-api-v1-documents-doc301-file-response
- name: GetDocumentsIdFileResponse
  property_count: 6
  slug: trackberry-com-get-documents-id-file-response
- name: PatchShipmentsIdRequest
  property_count: 11
  slug: trackberry-com-patch-shipments-id-request
- name: PostProductsProductidSupplierReferencesRequest
  property_count: 3
  slug: trackberry-com-post-products-productid-supplier-references-request
- name: PostWarehousesIdClosuresRequest
  property_count: 4
  slug: trackberry-com-post-warehouses-id-closures-request
- name: PostWarehousesIdClosuresResponse
  property_count: 6
  slug: trackberry-com-post-warehouses-id-closures-response
jsonld:
- class_count: 74
  name: Trackberry Com Context
  property_count: 72
  slug: trackberry-com-context
layout: provider
modified: '2026-11-26'
name: Trackberry
nav: Providers
network: true
overview: 'Trackberry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, Fresh Produce, Shipment Visibility, and Software-as-a-Service.


  The Trackberry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trackberry''s developer surface includes changelog, documentation, getting-started guide, API reference, pricing, support, and 20 more developer resources.'
plans:
- name: Trackberry Plans Pricing
  plan_count: 2
  slug: trackberry-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Trackberry API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: trackberry-com-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 32.6
    discoverability: 85.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trackberry Domain Security
  slug: trackberry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trackberry-com
tags:
- Logistics
- Supply Chain
- Fresh Produce
- Shipment Visibility
- Software-as-a-Service
website: https://trackberry.com/
---
