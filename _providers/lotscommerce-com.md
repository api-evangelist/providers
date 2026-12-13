---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: LotsStore API provides endpoints for managing products, inventory, orders, discounts and payments.
  name: LotsStore API
  slug: lotsstore-api
- description: 'LotsStore API as documented publicly: 76 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LotsStore API
  slug: lotscommerce-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/lotscommerce-com/capabilities/lotscommerce-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lotscommerce-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-www-security.txt
- group: operate
  href: https://artifacts.apis.io/lotscommerce-com/rate-limits/lotscommerce-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lotscommerce-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lotscommerce-com/plans/lotscommerce-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotscommerce-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/rules/lotscommerce-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotscommerce-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/json-ld/lotscommerce-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotscommerce-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/vocabulary/lotscommerce-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotscommerce-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/data-model/lotscommerce-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotscommerce-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotscommerce-com/changelog/lotscommerce-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotscommerce-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/conformance/lotscommerce-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotscommerce-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotscommerce-com/llms/lotscommerce-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotscommerce-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-lotscommerce-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-lotscommerce-security.txt
- group: agent
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotscommerce-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotscommerce-com/hosts/lotscommerce-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotscommerce-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotscommerce-com/vendors/lotscommerce-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotscommerce-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lotsstore.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsstore.app/changelog
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/security/lotscommerce-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotscommerce-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/security/lotscommerce-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotscommerce-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotsstore.app/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsstore.app/docs.md
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotsstore.app/docs.md
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsstore.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://lotsstore.app/blog
- group: operate
  title: ''
  type: Support
  url: https://support.lotsstore.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lotsstore.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lotsstore.app/privacy
coverage:
  checked: '2026-11-17'
  detail: Docs are public markdown but no OpenAPI or other machine‑readable spec was found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.lotsstore.app/openapi.json
  - status: 404
    url: https://api.lotsstore.app/openapi.yaml
  - status: 404
    url: https://api.lotsstore.app/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LotsStore provides an online store builder platform that enables businesses to create and manage their own e‑commerce storefronts with zero commission on sales. Users can customize their store, handle inventory, process orders, and integrate payment gateways like Stripe or Razorpay. The service offers features such as AI‑assisted dashboard assistance, WhatsApp alerts, multi‑currency support, and extensive documentation for developers. LotsStore emphasizes data security, nightly backups, and a no‑card‑required sign‑in flow, aiming to simplify online selling for small and medium enterprises.
image: https://lotsstore.app/og-image.png
json_schemas:
- name: GetApiV1LotsstoreStoresIdShippingSettingsResponse
  property_count: 7
  slug: lotscommerce-com-get-api-v1-lotsstore-stores-id-shipping-settings-response
- name: PatchApiV1LotsstoreStoresIdCustomersCustomeridTaxRequest
  property_count: 3
  slug: lotscommerce-com-patch-api-v1-lotsstore-stores-id-customers-customerid-tax-request
- name: PatchApiV1LotsstoreStoresIdShippingSettingsRequest
  property_count: 2
  slug: lotscommerce-com-patch-api-v1-lotsstore-stores-id-shipping-settings-request
- name: PatchApiV1LotsstoreStoresIdTaxSettingsRequest
  property_count: 3
  slug: lotscommerce-com-patch-api-v1-lotsstore-stores-id-tax-settings-request
- name: PostApiV1LotsstoreStoresIdPromotionsRequest
  property_count: 4
  slug: lotscommerce-com-post-api-v1-lotsstore-stores-id-promotions-request
- name: PostApiV1LotsstoreStoresIdTeamRequest
  property_count: 2
  slug: lotscommerce-com-post-api-v1-lotsstore-stores-id-team-request
jsonld:
- class_count: 31
  name: Lotscommerce Com Context
  property_count: 44
  slug: lotscommerce-com-context
layout: provider
modified: '2026-11-17'
name: LotsStore
nav: Providers
network: true
overview: 'LotsStore is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Software-as-a-Service, Store Builder, and Low Commission.


  The LotsStore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsStore''s developer surface includes changelog, documentation, API reference, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: LotsStore Plans Pricing
  plan_count: 4
  slug: lotscommerce-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: LotsStore Rate Limits
  slug: lotscommerce-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: LotsStore API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: lotscommerce-com-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lotscommerce-com/lotscommerce-com-2026-12-08T225352.png
security:
- kind: domain-security
  name: LotsStore Domain Security
  slug: lotscommerce-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: LotsStore Vulnerability Disclosure
  slug: lotscommerce-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lotscommerce-com
tags:
- E-Commerce
- Software-as-a-Service
- Store Builder
- Low Commission
website: https://lotsstore.app/
---
