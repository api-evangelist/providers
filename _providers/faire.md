---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API endpoints for retailers to browse products, place orders, and manage their account on Faire.
  name: Faire External API v2 (Retailer)
  slug: external-api-v2-retailer
- baseURL: https://www.faire.com
  baseurl_source: declared
  description: The External Api Oauth2 API from Faire — 2 operation(s) for external api oauth2.
  name: Faire External Api Oauth2 API
  slug: faire-external-api-oauth2-api
- baseURL: https://www.faire.com
  baseurl_source: declared
  description: The Products API from Faire — 3 operation(s) for products.
  name: Faire Products API
  slug: faire-products-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/faire/rules/faire-rules.yml
  title: ''
  type: Spectral
  url: rules/faire-rules.yml
- group: design
  href: https://artifacts.apis.io/faire/json-ld/faire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faire-context.jsonld
- group: design
  href: https://artifacts.apis.io/faire/vocabulary/faire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faire-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/faire/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/faire/data-model/faire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faire-data-model.yml
- group: design
  href: https://artifacts.apis.io/faire/conformance/faire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faire-conformance.yml
- group: auth
  href: https://artifacts.apis.io/faire/security/faire-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/faire-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faire/well-known/faire-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faire-security.txt
- group: auth
  href: https://artifacts.apis.io/faire/well-known/faire-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faire-api-security.txt
- group: agent
  href: https://artifacts.apis.io/faire/well-known/faire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faire-well-known.yml
- group: other
  href: https://artifacts.apis.io/faire/hosts/faire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faire-hosts.yml
- group: build
  href: https://artifacts.apis.io/faire/integrations/faire-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/faire-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/faire/vendors/faire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faire-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.faire.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://www.faire.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.faire.com/news
- group: auth
  href: https://artifacts.apis.io/faire/security/faire-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faire-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faire/security/faire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faire-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Faire
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fairewholesale
- group: company
  title: ''
  type: Website
  url: https://www.faire.com/
- group: other
  title: ''
  type: Developer
  url: https://developers.faire.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.faire.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faire.com/privacy
- group: commercial
  href: https://artifacts.apis.io/faire/plans/faire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/faire/rate-limits/faire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/faire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/faire/finops/faire-finops.yml
  title: ''
  type: FinOps
  url: finops/faire-finops.yml
created: '2026-05-08'
description: Faire is a wholesale marketplace that connects independent retailers with brands, providing a technology platform that streamlines product discovery, ordering, and inventory management. Founded in 2017, Faire powers hundreds of thousands of retailers and over 100,000 brands across more than 70,000 cities, facilitating millions of product sales each year. The company’s mission is to level the playing field for small businesses by offering tools that increase buying power, simplify workflows, and support local community growth. The External API v2 supports both brand‑side and retailer‑side operations, enabling management of products, orders, inventory, shipments, and returns, as well as browsing and purchasing for retailers.
finops:
- has_sources: true
  method: generated
  name: Faire Finops
  primary_unit: ''
  service_category: Marketplace
  slug: faire-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/faire.png
json_schemas:
- name: GetProductsProductidCustomTagsResponse
  property_count: 1
  slug: faire-get-products-productid-custom-tags-response
- name: PostApiExternalApiOauth2RevokeRequest
  property_count: 3
  slug: faire-post-api-external-api-oauth2-revoke-request
- name: PostApiExternalApiOauth2TokenRequest
  property_count: 6
  slug: faire-post-api-external-api-oauth2-token-request
- name: PostApiExternalApiOauth2TokenResponse
  property_count: 2
  slug: faire-post-api-external-api-oauth2-token-response
- name: PutProductsProductidCustomTagsRequest
  property_count: 1
  slug: faire-put-products-productid-custom-tags-request
- name: PutProductsProductidGeoRestrictionsRequest
  property_count: 1
  slug: faire-put-products-productid-geo-restrictions-request
jsonld:
- class_count: 9
  name: Faire Context
  property_count: 13
  slug: faire-context
layout: provider
modified: '2026-10-06'
name: Faire
nav: Providers
network: true
overview: 'Faire is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including External Api Oauth2 API, Products API, and 1 more. Tagged areas include Marketplace, Wholesale, Retail, E-Commerce, and B2B.


  The Faire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Faire''s developer surface includes support, engineering blog, and 25 more developer resources.'
plans:
- name: Faire Plans Pricing
  plan_count: 2
  slug: faire-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Faire Rate Limits
  slug: faire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Faire API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: faire-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 28.2
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 30.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/faire/faire-2026-10-11T185227.png
security:
- kind: domain-security
  name: Faire Domain Security
  slug: faire-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Faire Vulnerability Disclosure
  slug: faire-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faire
tags:
- Marketplace
- Wholesale
- Retail
- E-Commerce
- B2B
website: https://www.faire.com/
---
