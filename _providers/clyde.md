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
api_count: 5
apis:
- baseURL: https://api.joinclyde.com
  baseurl_source: declared
  description: The Contract Sales API from Clyde — 1 operation(s) for contract sales.
  name: Clyde Contract Sales API
  slug: clyde-contract-sales-api
- baseURL: https://api.joinclyde.com
  baseurl_source: declared
  description: The Orders API from Clyde — 2 operation(s) for orders.
  name: Clyde Orders API
  slug: clyde-orders-api
- baseURL: https://api.joinclyde.com
  baseurl_source: declared
  description: The Products API from Clyde — 3 operation(s) for products.
  name: Clyde Products API
  slug: clyde-products-api
- baseURL: https://api.joinclyde.com
  baseurl_source: declared
  description: The Taxonomies API from Clyde — 1 operation(s) for taxonomies.
  name: Clyde Taxonomies API
  slug: clyde-taxonomies-api
- baseURL: https://api.joinclyde.com
  baseurl_source: declared
  description: The Vouchers API from Clyde — 2 operation(s) for vouchers.
  name: Clyde Vouchers API
  slug: clyde-vouchers-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/clyde/rules/clyde-rules.yml
  title: ''
  type: Spectral
  url: rules/clyde-rules.yml
- group: design
  href: https://artifacts.apis.io/clyde/json-ld/clyde-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clyde-context.jsonld
- group: design
  href: https://artifacts.apis.io/clyde/vocabulary/clyde-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clyde-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clyde/data-model/clyde-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clyde-data-model.yml
- group: design
  href: https://artifacts.apis.io/clyde/conformance/clyde-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clyde-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clyde/llms/clyde-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clyde-llms.txt
- group: other
  href: https://artifacts.apis.io/clyde/hosts/clyde-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clyde-hosts.yml
- group: other
  href: https://artifacts.apis.io/clyde/vendors/clyde-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clyde-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinclyde.com/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinclyde.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinclyde.com/legal/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.joinclyde.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.joinclyde.com/docs/sfcc-quickstart
- group: auth
  href: https://artifacts.apis.io/clyde/security/clyde-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clyde-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinclyde.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.joinclyde.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinclyde.com/docs
- group: company
  title: ''
  type: Blog
  url: https://joinclyde.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.joinclyde.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://joinclyde.com/extended-warranty
- group: commercial
  href: https://artifacts.apis.io/clyde/terms/clyde-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clyde-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clyde/privacy/clyde-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clyde-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clyde/eligibility/clyde-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clyde-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clyde/data-license/clyde-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clyde-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: OpenAPI spec endpoints returned 401 unauthorized and no machine-readable contract was found.
  evidence:
  - status: 401
    url: https://api.joinclyde.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Clyde provides ownership enrichment solutions that help businesses drive lifetime value and revenue through extended warranty and product protection plans. Now part of Cover Genius, Clyde offers registration, resolution, and partnership tools for merchants to engage customers, automate issue resolution, and unlock cost savings. The platform includes documentation, a developer portal, and various integration points for insurance and warranty services.
image: https://joinclyde.com/og-image.jpg
json_schemas:
- name: PostContractSalesFbd13A8FB74649888925456843Ddc533ClaimsReque
  property_count: 13
  slug: clyde-post-contract-sales-fbd13-a8-fb74649888925456843-ddc533-claims-reque
- name: PostOrdersRequest
  property_count: 32
  slug: clyde-post-orders-request
- name: PostProductsBulkRequest
  property_count: 15
  slug: clyde-post-products-bulk-request
- name: PostProductsRequest
  property_count: 13
  slug: clyde-post-products-request
- name: PostTaxonomiesRequest
  property_count: 8
  slug: clyde-post-taxonomies-request
- name: PostVouchersBulkRequest
  property_count: 10
  slug: clyde-post-vouchers-bulk-request
jsonld:
- class_count: 16
  name: Clyde Context
  property_count: 53
  slug: clyde-context
layout: provider
modified: '2026-10-12'
name: Clyde
nav: Providers
network: true
overview: 'Clyde is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Contract Sales API, Orders API, Products API, and 2 more. Tagged areas include Extended Warranty, Product Registration, Shipping Protection, E‑commerce Integration, and Claims Processing.


  The Clyde catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clyde''s developer surface includes API reference, getting-started guide, documentation, engineering blog, support, pricing, and 18 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Clyde API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: clyde-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 32.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clyde/clyde-2026-11-03T124621.png
security:
- kind: domain-security
  name: Clyde Domain Security
  slug: clyde-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clyde
tags:
- Extended Warranty
- Product Registration
- Shipping Protection
- E‑commerce Integration
- Claims Processing
website: https://joinclyde.com
---
