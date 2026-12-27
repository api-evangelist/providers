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
    event_surface_described: verified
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
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Chowdeck food delivery platform
  name: Chowdeck API
  slug: chowdeck-api-2
- baseURL: https://api.chowdeck.com
  baseurl_source: declared
  description: Chowdeck API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Chowdeck API
  slug: chowdeck-api
artifact_total: 13
asyncapis:
- description: ''
  name: Chowdeck Webhooks
  slug: chowdeck-webhooks
common:
- group: design
  href: https://artifacts.apis.io/chowdeck/rules/chowdeck-rules.yml
  title: ''
  type: Spectral
  url: rules/chowdeck-rules.yml
- group: design
  href: https://artifacts.apis.io/chowdeck/json-ld/chowdeck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chowdeck-context.jsonld
- group: design
  href: https://artifacts.apis.io/chowdeck/vocabulary/chowdeck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chowdeck-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chowdeck/asyncapi/chowdeck-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chowdeck-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chowdeck/data-model/chowdeck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chowdeck-data-model.yml
- group: auth
  href: https://artifacts.apis.io/chowdeck/authentication/chowdeck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chowdeck-authentication.yml
- group: design
  href: https://artifacts.apis.io/chowdeck/conformance/chowdeck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chowdeck-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chowdeck/llms/chowdeck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chowdeck-llms.txt
- group: auth
  href: https://artifacts.apis.io/chowdeck/well-known/chowdeck-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chowdeck-help-security.txt
- group: agent
  href: https://artifacts.apis.io/chowdeck/well-known/chowdeck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chowdeck-well-known.yml
- group: other
  href: https://artifacts.apis.io/chowdeck/hosts/chowdeck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chowdeck-hosts.yml
- group: other
  href: https://artifacts.apis.io/chowdeck/vendors/chowdeck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chowdeck-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.chowdeck.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://chowdeck-api.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://chowdeck-api.readme.io/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.chowdeck.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chowdeck
- group: auth
  href: https://artifacts.apis.io/chowdeck/security/chowdeck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chowdeck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chowdeck.com
- group: company
  title: ''
  type: Blog
  url: https://chowdeck.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chowdeck.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chowdeck.com/terms
coverage:
  checked: '2026-12-14'
  detail: Documentation is hosted on readme.io and rendered as HTML, with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://chowdeck-api.readme.io/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Chowdeck is a food, grocery and local market delivery platform operating primarily in Nigeria and surrounding regions. It connects users with restaurants, pharmacies, local markets, and stores, offering fast delivery of meals, groceries, drinks, medicines, and everyday essentials. The service emphasizes convenience, a wide selection of products, and reliable delivery to enhance everyday shopping experiences for its customers.
image: https://chowdeck.com/images/chowdeck.png
json_schemas:
- name: PostMerchantDiscountRequest
  property_count: 11
  slug: chowdeck-post-merchant-discount-request
- name: PostRelayDeliveryFeeRequest
  property_count: 3
  slug: chowdeck-post-relay-delivery-fee-request
- name: PostRelayDeliveryFeeResponse
  property_count: 2
  slug: chowdeck-post-relay-delivery-fee-response
- name: PostRelayDeliveryRequest
  property_count: 8
  slug: chowdeck-post-relay-delivery-request
- name: PostRelayDeliveryResponse
  property_count: 3
  slug: chowdeck-post-relay-delivery-response
- name: PutMerchantDiscountReferenceRequest
  property_count: 4
  slug: chowdeck-put-merchant-discount-reference-request
jsonld:
- class_count: 14
  name: Chowdeck Context
  property_count: 25
  slug: chowdeck-context
layout: provider
modified: '2026-12-13'
name: Chowdeck
nav: Providers
network: true
overview: 'Chowdeck is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Food Delivery, Grocery, Marketplace, Nigeria, and E-Commerce.


  The Chowdeck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chowdeck''s developer surface includes authentication, support, API reference, getting-started guide, documentation, engineering blog, and 16 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Chowdeck API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: chowdeck-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 34.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Chowdeck Authentication
  slug: chowdeck-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Chowdeck Domain Security
  slug: chowdeck-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chowdeck
tags:
- Food Delivery
- Grocery
- Marketplace
- Nigeria
- E-Commerce
website: https://chowdeck.com
---
