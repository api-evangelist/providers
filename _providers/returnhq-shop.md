---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ReturnHQ provides a Shopify app API to read returns, exchanges, customers and manage approvals, rejections and receipt of requests.
  name: ReturnHQ API
  slug: returnhq-api
- baseURL: https://app.returnhq.shop
  baseurl_source: declared
  description: ReturnHQ API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: ReturnHQ API
  slug: returnhq-shop-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/returnhq-shop/plans/returnhq-shop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/returnhq-shop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/returnhq-shop/rules/returnhq-shop-rules.yml
  title: ''
  type: Spectral
  url: rules/returnhq-shop-rules.yml
- group: design
  href: https://artifacts.apis.io/returnhq-shop/json-ld/returnhq-shop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/returnhq-shop-context.jsonld
- group: design
  href: https://artifacts.apis.io/returnhq-shop/vocabulary/returnhq-shop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/returnhq-shop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/returnhq-shop/data-model/returnhq-shop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/returnhq-shop-data-model.yml
- group: operate
  href: https://artifacts.apis.io/returnhq-shop/changelog/returnhq-shop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/returnhq-shop-changelog.yml
- group: design
  href: https://artifacts.apis.io/returnhq-shop/conventions/returnhq-shop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/returnhq-shop-conventions.yml
- group: design
  href: https://artifacts.apis.io/returnhq-shop/conventions/returnhq-shop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/returnhq-shop-conventions.yml
- group: design
  href: https://artifacts.apis.io/returnhq-shop/conformance/returnhq-shop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/returnhq-shop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/returnhq-shop/llms/returnhq-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/returnhq-shop-llms.txt
- group: other
  href: https://artifacts.apis.io/returnhq-shop/hosts/returnhq-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/returnhq-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/returnhq-shop/vendors/returnhq-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/returnhq-shop-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://returnhq.shop/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://returnhq.shop/easebuzz-cod-refund-setup
- group: auth
  href: https://artifacts.apis.io/returnhq-shop/security/returnhq-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/returnhq-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://returnhq.shop
- group: docs
  title: ''
  type: Documentation
  url: https://returnhq.shop/docs/api
- group: company
  title: ''
  type: Blog
  url: https://returnhq.shop/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://returnhq.shop/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://returnhq.shop/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://returnhq.shop/terms
- group: docs
  title: ''
  type: Documentation
  url: https://returnhq.shop/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://returnhq.shop/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://returnhq.shop/api/mcp
  - status: 200
    url: https://returnhq.shop
  reason: partner-login
  state: gated
created: '2026-12-16'
description: ReturnHQ is a Shopify app that automates returns and exchanges for Indian direct‑to‑consumer brands. It provides a branded portal, reverse courier pickup, and refunds to UPI or bank accounts for COD orders. Merchants can configure custom return policies, automate approvals, and offer free exchanges or fee‑based returns. The platform integrates with major Indian couriers and supports multi‑channel refunds, helping stores reduce friction and retain sales.
image: https://returnhq.shop/og-image.png
json_schemas:
- name: GetApiV1CustomersResponse
  property_count: 4
  slug: returnhq-shop-get-api-v1-customers-response
- name: GetApiV1ReturnsRanResponse
  property_count: 1
  slug: returnhq-shop-get-api-v1-returns-ran-response
- name: GetApiV1ReturnsResponse
  property_count: 3
  slug: returnhq-shop-get-api-v1-returns-response
- name: PostApiV1ReturnsRanReceiveRequest
  property_count: 2
  slug: returnhq-shop-post-api-v1-returns-ran-receive-request
- name: PostApiV1ReturnsRanRejectRequest
  property_count: 1
  slug: returnhq-shop-post-api-v1-returns-ran-reject-request
- name: PostApiV1ReturnsResponse
  property_count: 21
  slug: returnhq-shop-post-api-v1-returns-response
jsonld:
- class_count: 12
  name: Returnhq Shop Context
  property_count: 30
  slug: returnhq-shop-context
layout: provider
modified: '2026-12-16'
name: ReturnHQ
nav: Providers
network: true
overview: 'ReturnHQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Returns, Shopify, Automation, and Indian D2C.


  The ReturnHQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReturnHQ''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: ReturnHQ Plans Pricing
  plan_count: 2
  slug: returnhq-shop-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: ReturnHQ API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 1
  slug: returnhq-shop-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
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
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReturnHQ Domain Security
  slug: returnhq-shop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: returnhq-shop
tags:
- Company
- Returns
- Shopify
- Automation
- Indian D2C
website: https://returnhq.shop
---
