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
  score: 30.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Rebuyengine developers
  name: Rebuyengine API
  slug: rebuyengine-api-2
- baseURL: https://rebuyengine.com
  baseurl_source: declared
  description: Rebuyengine API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Rebuyengine API
  slug: rebuyengine-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/rebuyengine/plans/rebuyengine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rebuyengine-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rebuyengine/rules/rebuyengine-rules.yml
  title: ''
  type: Spectral
  url: rules/rebuyengine-rules.yml
- group: design
  href: https://artifacts.apis.io/rebuyengine/json-ld/rebuyengine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rebuyengine-context.jsonld
- group: design
  href: https://artifacts.apis.io/rebuyengine/vocabulary/rebuyengine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rebuyengine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rebuyengine/data-model/rebuyengine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebuyengine-data-model.yml
- group: design
  href: https://artifacts.apis.io/rebuyengine/conventions/rebuyengine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rebuyengine-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rebuyengine/authentication/rebuyengine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebuyengine-authentication.yml
- group: design
  href: https://artifacts.apis.io/rebuyengine/conformance/rebuyengine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rebuyengine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rebuyengine/llms/rebuyengine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebuyengine-llms.txt
- group: auth
  href: https://artifacts.apis.io/rebuyengine/well-known/rebuyengine-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rebuyengine-help-security.txt
- group: agent
  href: https://artifacts.apis.io/rebuyengine/well-known/rebuyengine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebuyengine-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebuyengine/hosts/rebuyengine-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rebuyengine-hosts.yml
- group: other
  href: https://artifacts.apis.io/rebuyengine/vendors/rebuyengine-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rebuyengine-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rebuyengine.com/
- group: operate
  title: ''
  type: Support
  url: https://help.rebuyengine.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rebuyengine.com/
- group: auth
  title: ''
  type: Security
  url: https://www.rebuyengine.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebuyengine.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rebuyengine.com/pricing
- group: start
  title: ''
  type: Login
  url: https://rebuyengine.com/admin/login
- group: company
  title: ''
  type: Blog
  url: https://www.rebuyengine.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rebuyengine.com/reference/recommended/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.rebuyengine.com/guides/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rebuyengine.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rebuyengine
- group: auth
  href: https://artifacts.apis.io/rebuyengine/security/rebuyengine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebuyengine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rebuyengine.com
coverage:
  checked: '2026-12-24'
  detail: Developer reference page provides HTML docs but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://developers.rebuyengine.com/reference/recommended/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Rebuyengine provides a suite of Shopify apps that enable merchants to increase average order value through upsells, cross‑sells, smart cart features, dynamic bundles, and post‑purchase monetization. Their platform leverages AI‑driven recommendation engines and a proprietary identity graph of over 200 million profiles to deliver personalized shopping experiences. Rebuyengine serves enterprises and growing brands with tools for A/B testing, landing page optimization, and integration with major ecommerce services such as Klaviyo, Yotpo, Recharge, and Tapcart. The company offers a free trial and tiered pricing starting at $25 per month, aiming to boost revenue and customer engagement for Shopify merchants worldwide.
image: https://www.rebuyengine.com/hubfs/Homepage%20_%20Open%20Graph.png
json_schemas:
- name: GetApiV1ProductsCollectionsResponse
  property_count: 1
  slug: rebuyengine-get-api-v1-products-collections-response
- name: GetApiV1ProductsPurchasedResponse
  property_count: 2
  slug: rebuyengine-get-api-v1-products-purchased-response
- name: GetApiV1ProductsStaticResponse
  property_count: 1
  slug: rebuyengine-get-api-v1-products-static-response
- name: GetApiV1ProductsViewedResponse
  property_count: 1
  slug: rebuyengine-get-api-v1-products-viewed-response
jsonld:
- class_count: 4
  name: Rebuyengine Context
  property_count: 2
  slug: rebuyengine-context
layout: provider
modified: '2026-12-20'
name: Rebuyengine
nav: Providers
network: true
overview: 'Rebuyengine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Shopify, Artificial Intelligence, and Personalization.


  The Rebuyengine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rebuyengine''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Rebuyengine Plans Pricing
  plan_count: 40
  slug: rebuyengine-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Rebuyengine API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: rebuyengine-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 40.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rebuyengine Authentication
  slug: rebuyengine-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rebuyengine Domain Security
  slug: rebuyengine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rebuyengine
tags:
- Company
- E-Commerce
- Shopify
- Artificial Intelligence
- Personalization
website: https://rebuyengine.com
---
