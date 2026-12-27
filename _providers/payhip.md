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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Payhip Agentic Access
  operation_count: 8
  slug: payhip-agentic-access
  summary_line: 8 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://payhip.com/api/v2
  baseurl_source: declared
  description: Create, list, and retrieve discount coupons.
  name: Payhip Coupons API
  slug: payhip-coupons-api
- baseURL: https://payhip.com/api/v2
  baseurl_source: declared
  description: Verify and manage software license keys issued for Payhip products.
  name: Payhip License Keys API
  slug: payhip-license-keys-api
artifact_total: 20
asyncapis:
- description: ''
  name: Payhip Webhooks
  slug: payhip-webhooks
collections:
- collection_type: open
  name: Payhip Coupons API
  slug: open-payhip-coupons-api
- collection_type: open
  name: Payhip Coupons License Keys API
  slug: open-payhip-license-keys-api
- collection_type: open
  name: Payhip API
  slug: open-payhip
common:
- group: design
  href: https://artifacts.apis.io/payhip/rules/payhip-rules.yml
  title: ''
  type: Spectral
  url: rules/payhip-rules.yml
- group: design
  href: https://artifacts.apis.io/payhip/json-ld/payhip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payhip-context.jsonld
- group: design
  href: https://artifacts.apis.io/payhip/vocabulary/payhip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payhip-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payhip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payhip/asyncapi/payhip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/payhip-webhooks.yml
- group: design
  href: https://artifacts.apis.io/payhip/data-model/payhip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payhip-data-model.yml
- group: operate
  href: https://artifacts.apis.io/payhip/changelog/payhip-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payhip-changelog.yml
- group: design
  href: https://artifacts.apis.io/payhip/errors/payhip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payhip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payhip/conformance/payhip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payhip-conformance.yml
- group: other
  href: https://artifacts.apis.io/payhip/hosts/payhip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payhip-hosts.yml
- group: build
  href: https://artifacts.apis.io/payhip/integrations/payhip-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/payhip-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/payhip/vendors/payhip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payhip-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.payhip.com/category/40-getting-started
- group: company
  title: ''
  type: Blog
  url: https://payhip.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://payhip.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/payhip/capabilities/payhip-capability-edges.yml
  title: Payhip Business Capability Map
  type: CapabilityMap
  url: capabilities/payhip-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payhip/agentic-access/payhip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payhip-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payhip/security/payhip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payhip-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payhip/authentication/payhip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payhip-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payhip
- group: company
  title: ''
  type: Website
  url: https://payhip.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.payhip.com/category/48-developer
- group: docs
  title: ''
  type: APIReference
  url: https://payhip.com/api-reference
- group: commercial
  href: https://artifacts.apis.io/payhip/plans/payhip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payhip-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/payhip/rate-limits/payhip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payhip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payhip/finops/payhip-finops.yml
  title: ''
  type: FinOps
  url: finops/payhip-finops.yml
created: '2026-07-05'
description: Payhip is an all-in-one e-commerce platform that lets creators sell digital downloads, online courses, memberships, coupons, and physical products directly to their audience, with hosted storefronts and checkout. Its public REST API (base https://payhip.com/api/v2) currently exposes programmatic management of Coupons and verification/management of software License Keys, authenticated with an API key or a per-product secret key. Order, customer, and transaction data is delivered to applications through signed webhooks (paid, refunded, subscription.created, subscription.deleted) rather than through pollable REST resources.
finops:
- has_sources: true
  method: generated
  name: Payhip Finops
  primary_unit: ''
  service_category: E-commerce Platform
  slug: payhip-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payhip.png
json_schemas:
- name: CouponEnvelope
  property_count: 1
  slug: payhip-coupon-envelope
- name: CouponInput
  property_count: 11
  slug: payhip-coupon-input
- name: Coupon
  property_count: 13
  slug: payhip-coupon
- name: LicenseEnvelope
  property_count: 1
  slug: payhip-license-envelope
- name: LicenseKeyRef
  property_count: 1
  slug: payhip-license-key-ref
jsonld:
- class_count: 8
  name: Payhip Context
  property_count: 32
  slug: payhip-context
layout: provider
modified: '2026-10-06'
name: Payhip
nav: Providers
network: true
overview: 'Payhip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Coupons API and License Keys API. Tagged areas include E-Commerce, Digital Products, Membership, Creators, and Coupons.


  The Payhip catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Payhip''s developer surface includes changelog, getting-started guide, engineering blog, authentication, documentation, API reference, and 20 more developer resources.'
plans:
- name: Payhip Plans Pricing
  plan_count: 3
  slug: payhip-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Payhip Rate Limits
  slug: payhip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Payhip API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: payhip-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.85
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 44.8
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payhip/payhip-2026-08-07T191637.png
security:
- kind: authentication
  name: Payhip Authentication
  slug: payhip-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Payhip Domain Security
  slug: payhip-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: payhip-getting-started
  url: https://artifacts.apis.io/payhip/skills/payhip-getting-started.md
slug: payhip
tags:
- E-Commerce
- Digital Products
- Membership
- Creators
- Coupons
- License Keys
- Webhook
- Payments
website: https://payhip.com
---
