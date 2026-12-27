---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for managing products, variants, offer codes, custom fields, sales, subscribers, license keys, resource subscriptions (webhooks), and the authenticated user account on Gumroad. Authentication
  name: Gumroad v2 API
  slug: v2-api
- baseURL: https://api.gumroad.com
  baseurl_source: declared
  description: Gumroad API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Gumroad API
  slug: gumroad-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/gumroad/rules/gumroad-rules.yml
  title: ''
  type: Spectral
  url: rules/gumroad-rules.yml
- group: design
  href: https://artifacts.apis.io/gumroad/json-ld/gumroad-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gumroad-context.jsonld
- group: design
  href: https://artifacts.apis.io/gumroad/vocabulary/gumroad-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gumroad-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gumroad/data-model/gumroad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gumroad-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gumroad/authentication/gumroad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gumroad-authentication.yml
- group: design
  href: https://artifacts.apis.io/gumroad/conformance/gumroad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gumroad-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/gumroad/plans/gumroad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gumroad-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gumroad/llms/gumroad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gumroad-llms.txt
- group: agent
  href: https://artifacts.apis.io/gumroad/well-known/gumroad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gumroad-well-known.yml
- group: other
  href: https://artifacts.apis.io/gumroad/hosts/gumroad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gumroad-hosts.yml
- group: build
  href: https://artifacts.apis.io/gumroad/integrations/gumroad-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gumroad-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gumroad/vendors/gumroad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gumroad-vendors.yml
- group: build
  href: https://artifacts.apis.io/gumroad/packages/gumroad-packages.yml
  title: ''
  type: SDKs
  url: packages/gumroad-packages.yml
- group: build
  href: https://artifacts.apis.io/gumroad/packages/gumroad-packages.yml
  title: ''
  type: Packages
  url: packages/gumroad-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gumroad.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gumroad.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gumroad.com/privacy
- group: start
  title: ''
  type: Login
  url: https://gumroad.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gumroad.com/
- group: company
  title: ''
  type: Blog
  url: https://gumroad.com/blog
- group: auth
  href: https://artifacts.apis.io/gumroad/security/gumroad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gumroad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gumroad.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.gumroad.com/api
- group: operate
  title: ''
  type: Help Center
  url: https://gumroad.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://gumroad.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://gumroad.com/signup
- group: other
  title: ''
  type: Discover
  url: https://gumroad.com/discover
- group: operate
  title: ''
  type: Support
  url: https://gumroad.com/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gumroad
coverage:
  checked: '2026-12-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.gumroad.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Gumroad is a digital commerce platform that lets creators sell e-books, courses, software, memberships, music, and physical goods directly to their audience without needing a storefront, with built-in checkout, licensing, affiliate management, and analytics. The Gumroad v2 REST API provides programmatic access to products, sales, subscribers, offer codes, license keys, customers, and the authenticated user account. Authentication uses OAuth 2.0 access tokens passed in the Authorization header.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gumroad.png
json_schemas:
- name: GetV2SalesFo8TxnDvxyabdavg97YQResponse
  property_count: 2
  slug: gumroad-get-v2-sales-fo8-txn-dvxyabdavg97-yqresponse
- name: GetV2SalesResponse
  property_count: 4
  slug: gumroad-get-v2-sales-response
- name: PostProductsRequest
  property_count: 20
  slug: gumroad-post-products-request
- name: PutV2ProductsAM3Cddc5Dlrsdkzp0RfhaDisableResponse
  property_count: 33
  slug: gumroad-put-v2-products-am3-cddc5-dlrsdkzp0-rfha-disable-response
- name: PutV2SalesAM3Cddc5Dlrsdkzp0RfhaMarkAsShippedResponse
  property_count: 2
  slug: gumroad-put-v2-sales-am3-cddc5-dlrsdkzp0-rfha-mark-as-shipped-response
- name: PutV2SalesAM3Cddc5Dlrsdkzp0RfhaRefundResponse
  property_count: 2
  slug: gumroad-put-v2-sales-am3-cddc5-dlrsdkzp0-rfha-refund-response
jsonld:
- class_count: 120
  name: Gumroad Context
  property_count: 115
  slug: gumroad-context
layout: provider
modified: '2026-10-06'
name: Gumroad
nav: Providers
network: true
overview: 'Gumroad is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including v2 API, and 1 more. Tagged areas include Digital Commerce, Creator Economy, Digital Products, Membership, and License Keys.


  The Gumroad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gumroad''s developer surface includes authentication, engineering blog, documentation, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: Gumroad Plans Pricing
  plan_count: 2
  slug: gumroad-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Gumroad API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: gumroad-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 39.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.14
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 40.1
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gumroad/gumroad-2026-06-20T182434.png
security:
- kind: authentication
  name: Gumroad Authentication
  slug: gumroad-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gumroad Domain Security
  slug: gumroad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gumroad
tags:
- Digital Commerce
- Creator Economy
- Digital Products
- Membership
- License Keys
- Affiliates
- E-Commerce
website: https://gumroad.com
---
