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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Collections API from Curios — 2 operation(s) for collections.
  name: Curios Collections API
  slug: curios-collections-api
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Contracts API from Curios — 3 operation(s) for contracts.
  name: Curios Contracts API
  slug: curios-contracts-api
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Customers API from Curios — 3 operation(s) for customers.
  name: Curios Customers API
  slug: curios-customers-api
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Listings API from Curios — 2 operation(s) for listings.
  name: Curios Listings API
  slug: curios-listings-api
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Orders API from Curios — 3 operation(s) for orders.
  name: Curios Orders API
  slug: curios-orders-api
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Projects API from Curios — 2 operation(s) for projects.
  name: Curios Projects API
  slug: curios-projects-api
- baseURL: https://marketplace-api.curios.com
  baseurl_source: declared
  description: The Tokens API from Curios — 2 operation(s) for tokens.
  name: Curios Tokens API
  slug: curios-tokens-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/curios/plans/curios-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curios-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curios/rules/curios-rules.yml
  title: ''
  type: Spectral
  url: rules/curios-rules.yml
- group: design
  href: https://artifacts.apis.io/curios/json-ld/curios-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/curios-context.jsonld
- group: design
  href: https://artifacts.apis.io/curios/vocabulary/curios-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curios-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/curios/data-model/curios-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curios-data-model.yml
- group: design
  href: https://artifacts.apis.io/curios/conventions/curios-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curios-conventions.yml
- group: auth
  href: https://artifacts.apis.io/curios/authentication/curios-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curios-authentication.yml
- group: design
  href: https://artifacts.apis.io/curios/conformance/curios-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curios-conformance.yml
- group: other
  href: https://artifacts.apis.io/curios/hosts/curios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curios-hosts.yml
- group: other
  href: https://artifacts.apis.io/curios/vendors/curios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curios-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curios.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.curios.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curios.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://studio.curios.com/kb/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://content.curios.com/docs/casper
- group: docs
  title: ''
  type: Documentation
  url: https://docs.curios.com/
- group: auth
  href: https://artifacts.apis.io/curios/security/curios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.curios.com/
- group: other
  href: https://artifacts.apis.io/curios/privacy/curios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curios-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/curios/terms/curios-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curios-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curios/eligibility/curios-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curios-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/curios/data-license/curios-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curios-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.curios.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Curios builds Web3, blockchain and AI technologies, offering a digital content marketplace for creators such as musicians, authors, comedians, and developers. The platform enables creators to sell directly to fans, retain 100% of revenue, and access audience data, while providing APIs for commerce, analytics, and integration. Curios also offers a mobile app and supports NFT and tokenized content, positioning itself as a creator‑first commerce solution.
json_schemas:
- name: PostCustomersCustomeridRequest
  property_count: 2
  slug: curios-post-customers-customerid-request
- name: PostCustomersRequest
  property_count: 8
  slug: curios-post-customers-request
- name: PostOrdersOrderidRequest
  property_count: 1
  slug: curios-post-orders-orderid-request
jsonld:
- class_count: 3
  name: Curios Context
  property_count: 8
  slug: curios-context
layout: provider
modified: '2026-10-12'
name: Curios
nav: Providers
network: true
overview: 'Curios is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Collections API, Contracts API, Customers API, and 4 more. Tagged areas include Company, Marketplace, Web3, and Creators.


  The Curios catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Curios'' developer surface includes authentication, support, pricing, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Curios Plans Pricing
  plan_count: 4
  slug: curios-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Curios API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: curios-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 33.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/curios/curios-2026-11-03T125902.png
security:
- kind: authentication
  name: Curios Authentication
  slug: curios-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Curios Domain Security
  slug: curios-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: curios
tags:
- Company
- Marketplace
- Web3
- Creators
website: https://www.curios.com/
---
