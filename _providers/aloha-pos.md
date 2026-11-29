---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Aloha POS Agentic Access
  operation_count: 14
  slug: aloha-pos-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- description: Aloha Cloud-specific endpoints including the In-Store API server (gRPC, default port 50051, 127.0.0.1) for local POS connectivity and the Business Services Layer (BSL) Order Service for routing online
  name: Aloha Cloud APIs
  slug: aloha-cloud-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Item and item-price management.
  name: Aloha POS Catalog API
  slug: aloha-pos-catalog-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Menu structure and details.
  name: Aloha POS Menu API
  slug: aloha-pos-menu-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Order creation and lookup.
  name: Aloha POS Order API
  slug: aloha-pos-order-api
- baseURL: https://api.ncr.com
  baseurl_source: declared
  description: Site (location) provisioning and lookup.
  name: Aloha POS Site API
  slug: aloha-pos-site-api
artifact_total: 31
collections:
- collection_type: open
  name: NCR Voyix Commerce Platform APIs (Aloha) Catalog API
  slug: open-aloha-pos-catalog-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs (Aloha) Catalog Menu API
  slug: open-aloha-pos-menu-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs (Aloha) Catalog Order API
  slug: open-aloha-pos-order-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs (Aloha) Catalog Site API
  slug: open-aloha-pos-site-api
- collection_type: open
  name: NCR Voyix Commerce Platform APIs (Aloha)
  slug: open-ncr-voyix-platform
common:
- group: agent
  href: https://artifacts.apis.io/aloha-pos/agentic-access/aloha-pos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aloha-pos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aloha-pos/security/aloha-pos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aloha-pos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aloha-pos/authentication/aloha-pos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aloha-pos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.alohapos.com/
- group: other
  title: ''
  type: Developer
  url: https://developer.ncrvoyix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ncrvoyix.com/restaurant/aloha-pos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NCRVoyix-Corporation
- group: other
  title: ''
  type: APIExplorer
  url: https://developer.ncrvoyix.com/portals/dev-portal/api-explorer
- group: auth
  title: HMAC (AccessKey) Authentication
  type: Authentication
  url: https://github.com/NCRVoyix-Corporation/ncr-bsp-hmac
- group: design
  href: https://artifacts.apis.io/aloha-pos/rules/ncr-voyix-platform-rules.yml
  title: ''
  type: Rules
  url: rules/ncr-voyix-platform-rules.yml
- group: docs
  href: https://artifacts.apis.io/aloha-pos/json-schema/
  title: ''
  type: JSONSchema
  url: json-schema/
- group: design
  href: https://artifacts.apis.io/aloha-pos/json-ld/aloha-pos-ncr-voyix-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aloha-pos-ncr-voyix-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/aloha-pos/vocabulary/aloha-pos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aloha-pos-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/aloha-pos/plans/aloha-pos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aloha-pos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aloha-pos/rate-limits/aloha-pos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aloha-pos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aloha-pos/finops/aloha-pos-finops.yml
  title: ''
  type: FinOps
  url: finops/aloha-pos-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ncrvoyix.com/resources/blog
created: '2026-05-08'
description: Aloha POS is a restaurant point-of-sale platform from NCR Voyix. The NCR Voyix Developer Experience exposes APIs for Aloha (cloud and on-premise) covering site, store, menu, order, payment, and reporting integrations as part of the broader NCR Voyix Commerce Platform.
examples:
- key_count: 4
  name: Ncr Voyix Platform Create Order Example
  slug: ncr-voyix-platform-create-order-example
- key_count: 4
  name: Ncr Voyix Platform Create Site Example
  slug: ncr-voyix-platform-create-site-example
- key_count: 5
  name: Ncr Voyix Platform Put Catalog Item Example
  slug: ncr-voyix-platform-put-catalog-item-example
- key_count: 5
  name: Ncr Voyix Platform Put Item Price Example
  slug: ncr-voyix-platform-put-item-price-example
finops:
- has_sources: true
  method: generated
  name: Aloha POS Finops
  primary_unit: ''
  service_category: Payments & POS
  slug: aloha-pos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aloha-pos.png
json_schemas:
- name: ItemPrice
  property_count: 6
  slug: ncr-voyix-platform-item-price
- name: Item
  property_count: 6
  slug: ncr-voyix-platform-item
- name: Order
  property_count: 5
  slug: ncr-voyix-platform-order
- name: Site
  property_count: 5
  slug: ncr-voyix-platform-site
json_structures:
- name: Ncr Voyix Platform Item Price Structure
  property_count: 6
  slug: ncr-voyix-platform-item-price-structure
- name: Ncr Voyix Platform Item Structure
  property_count: 6
  slug: ncr-voyix-platform-item-structure
- name: Ncr Voyix Platform Order Structure
  property_count: 5
  slug: ncr-voyix-platform-order-structure
- name: Ncr Voyix Platform Site Structure
  property_count: 5
  slug: ncr-voyix-platform-site-structure
jsonld:
- class_count: 4
  name: Aloha Pos Ncr Voyix Platform Context
  property_count: 33
  slug: aloha-pos-ncr-voyix-platform-context
layout: provider
modified: '2026-06-02'
name: Aloha POS
nav: Providers
network: true
overview: 'Aloha POS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Menu API, Order API, and 2 more. Tagged areas include Point-of-Sale, Restaurant, Hospitality, and NCR.


  The Aloha POS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Aloha POS''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Aloha POS Plans Pricing
  plan_count: 2
  slug: aloha-pos-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Aloha POS Rate Limits
  slug: aloha-pos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Aloha POS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aloha-pos-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Aloha POS — ncr voyix platform rules
  rule_count: 29
  severity_counts:
    error: 8
    hint: 0
    info: 7
    warn: 14
  slug: ncr-voyix-platform-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 63.1
    developer_ergonomics: 26.2
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/aloha-pos/aloha-pos-2026-06-20T171543.png
security:
- kind: authentication
  name: Aloha POS Authentication
  slug: aloha-pos-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Aloha POS Domain Security
  slug: aloha-pos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aloha-pos
tags:
- Point-of-Sale
- Restaurant
- Hospitality
- NCR
website: https://www.alohapos.com/
---
