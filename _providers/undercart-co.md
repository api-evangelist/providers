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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Undercart REST API providing access to store intelligence data.
  name: Undercart API
  slug: undercart-api
- baseURL: https://undercart.co
  baseurl_source: declared
  description: Undercart API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Undercart API
  slug: undercart-co-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/undercart-co/capabilities/undercart-co-capability-edges.yml
  title: Undercart Business Capability Map
  type: CapabilityMap
  url: capabilities/undercart-co-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/undercart-co/rules/undercart-co-rules.yml
  title: ''
  type: Spectral
  url: rules/undercart-co-rules.yml
- group: design
  href: https://artifacts.apis.io/undercart-co/json-ld/undercart-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/undercart-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/undercart-co/vocabulary/undercart-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/undercart-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/undercart-co/data-model/undercart-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/undercart-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/undercart-co/conformance/undercart-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/undercart-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/undercart-co/llms/undercart-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/undercart-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/undercart-co/well-known/undercart-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/undercart-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/undercart-co/hosts/undercart-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/undercart-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/undercart-co/vendors/undercart-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/undercart-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://undercart.co/terms
- group: operate
  title: ''
  type: Support
  url: https://undercart.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://undercart.co/privacy
- group: start
  title: ''
  type: Login
  url: https://undercart.co/login
- group: docs
  title: ''
  type: Documentation
  url: https://undercart.co/docs
- group: company
  title: ''
  type: Blog
  url: https://undercart.co/blog
- group: auth
  href: https://artifacts.apis.io/undercart-co/security/undercart-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/undercart-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://undercart.co/
coverage:
  checked: '2026-11-27'
  detail: API documentation is HTML without a discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://undercart.co/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Undercart provides a Shopify store intelligence platform offering revenue estimation, technology‑stack detection, advertising intelligence, and competitive analysis for hundreds of thousands of merchants. Users can access insights via a web dashboard, CSV export, a REST API, and a Chrome extension, with a free tier allowing limited lookups and searches. The service helps Shopify app vendors, marketers, and analysts understand store performance and tech ecosystems.
image: https://undercart.co/opengraph-image?a350c5e9773e4f69
json_schemas:
- name: GetApiV1StoresResponse
  property_count: 3
  slug: undercart-co-get-api-v1-stores-response
- name: GetApiV1StoresStoreidResponse
  property_count: 2
  slug: undercart-co-get-api-v1-stores-storeid-response
- name: GetApiV1StoresStoreidRevenueResponse
  property_count: 2
  slug: undercart-co-get-api-v1-stores-storeid-revenue-response
- name: GetApiV1StoresStoreidTechResponse
  property_count: 2
  slug: undercart-co-get-api-v1-stores-storeid-tech-response
- name: PostApiV1StoresLookupRequest
  property_count: 1
  slug: undercart-co-post-api-v1-stores-lookup-request
- name: PostApiV1StoresLookupResponse
  property_count: 2
  slug: undercart-co-post-api-v1-stores-lookup-response
jsonld:
- class_count: 6
  name: Undercart Co Context
  property_count: 4
  slug: undercart-co-context
layout: provider
modified: '2026-11-27'
name: Undercart
nav: Providers
network: true
overview: 'Undercart is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopify, Intelligence, Analytics, and E-Commerce.


  The Undercart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Undercart''s developer surface includes support, documentation, engineering blog, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Undercart API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: undercart-co-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Undercart Domain Security
  slug: undercart-co-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: undercart-co
tags:
- Company
- Shopify
- Intelligence
- Analytics
- E-Commerce
website: https://undercart.co/
---
