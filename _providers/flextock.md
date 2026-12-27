---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.flextock.com
  baseurl_source: declared
  description: Flextock API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Flextock API
  slug: flextock-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/flextock/rules/flextock-rules.yml
  title: ''
  type: Spectral
  url: rules/flextock-rules.yml
- group: design
  href: https://artifacts.apis.io/flextock/json-ld/flextock-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flextock-context.jsonld
- group: design
  href: https://artifacts.apis.io/flextock/vocabulary/flextock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flextock-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flextock/data-model/flextock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flextock-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flextock/changelog/flextock-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flextock-changelog.yml
- group: auth
  href: https://artifacts.apis.io/flextock/authentication/flextock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flextock-authentication.yml
- group: design
  href: https://artifacts.apis.io/flextock/conformance/flextock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flextock-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flextock/llms/flextock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flextock-llms.txt
- group: other
  href: https://artifacts.apis.io/flextock/a2a/flextock-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flextock-a2a.yml
- group: agent
  href: https://artifacts.apis.io/flextock/well-known/flextock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flextock-well-known.yml
- group: other
  href: https://artifacts.apis.io/flextock/hosts/flextock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flextock-hosts.yml
- group: other
  href: https://artifacts.apis.io/flextock/vendors/flextock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flextock-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.flextock.com/introduction
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flextock.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.flextock.com/blog-and-press/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.flextock.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.flextock.com/blog-and-press/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.flextock.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.flextock.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.flextock.com`
- group: auth
  href: https://artifacts.apis.io/flextock/security/flextock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flextock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.flextock.com
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API or docs hosts despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.flextock.com/openapi.json
  - status: 0
    url: https://docs.flextock.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Flextock provides end‑to‑end fulfilment solutions for businesses, streamlining inventory, order management, and shipping across the Middle East and Africa. Their platform integrates order processing, warehouse operations, and delivery aggregation, offering a unified dashboard and API‑driven automation to improve accuracy, reduce costs, and accelerate commerce for retailers and brands.
image: https://cdn.prod.website-files.com/6540d71c90ddd7ce59ed68f8/6666b86a0da600e7080ac7c3_xlogo%20with%20bg%20dark.png
json_schemas:
- name: PatchExternalIntegrationUpdateProductRequest
  property_count: 6
  slug: flextock-patch-external-integration-update-product-request
- name: PostExternalIntegrationCreateOrderRequest
  property_count: 16
  slug: flextock-post-external-integration-create-order-request
- name: PostExternalIntegrationCreateProductsRequest
  property_count: 7
  slug: flextock-post-external-integration-create-products-request
- name: PostExternalIntegrationCreateReturnOrderRequest
  property_count: 8
  slug: flextock-post-external-integration-create-return-order-request
- name: PostExternalIntegrationInventoryLevelsResponse
  property_count: 10
  slug: flextock-post-external-integration-inventory-levels-response
- name: PostExternalIntegrationListProductsResponse
  property_count: 7
  slug: flextock-post-external-integration-list-products-response
jsonld:
- class_count: 23
  name: Flextock Context
  property_count: 63
  slug: flextock-context
layout: provider
modified: '2026-12-16'
name: Flextock
nav: Providers
network: true
overview: 'Flextock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fulfilment, Logistics, Middle East, and Africa.


  The Flextock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flextock''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Flextock API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: flextock-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - middle-east
  previous_composite: 30.9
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
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flextock Authentication
  slug: flextock-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flextock Domain Security
  slug: flextock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flextock
tags:
- Company
- Fulfilment
- Logistics
- Middle East
- Africa
website: http://www.flextock.com
---
