---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.paysimple.com
  baseurl_source: declared
  description: 'PaySimple API as documented publicly: 24 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: PaySimple API
  slug: paysimple-api
artifact_total: 14
asyncapis:
- description: ''
  name: Paysimple Webhooks
  slug: paysimple-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/paysimple/plans/paysimple-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paysimple-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paysimple/rules/paysimple-rules.yml
  title: ''
  type: Spectral
  url: rules/paysimple-rules.yml
- group: design
  href: https://artifacts.apis.io/paysimple/json-ld/paysimple-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paysimple-context.jsonld
- group: design
  href: https://artifacts.apis.io/paysimple/vocabulary/paysimple-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paysimple-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paysimple/asyncapi/paysimple-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paysimple-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paysimple/data-model/paysimple-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paysimple-data-model.yml
- group: start
  href: https://artifacts.apis.io/paysimple/sandbox/paysimple-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paysimple-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/paysimple/authentication/paysimple-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paysimple-authentication.yml
- group: design
  href: https://artifacts.apis.io/paysimple/conformance/paysimple-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paysimple-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paysimple/llms/paysimple-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paysimple-llms.txt
- group: agent
  href: https://artifacts.apis.io/paysimple/well-known/paysimple-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paysimple-well-known.yml
- group: other
  href: https://artifacts.apis.io/paysimple/hosts/paysimple-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paysimple-hosts.yml
- group: other
  href: https://artifacts.apis.io/paysimple/vendors/paysimple-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paysimple-vendors.yml
- group: build
  href: https://artifacts.apis.io/paysimple/packages/paysimple-packages.yml
  title: ''
  type: SDKs
  url: packages/paysimple-packages.yml
- group: build
  href: https://artifacts.apis.io/paysimple/packages/paysimple-packages.yml
  title: ''
  type: Packages
  url: packages/paysimple-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://paysimple.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://paysimple.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.paysimple.com/docs/paysimplejs-getting-started
- group: auth
  href: https://artifacts.apis.io/paysimple/security/paysimple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paysimple-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paysimple.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paysimple.com/developer-portal/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.paysimple.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.paysimple.com/reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paysimple.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paysimple.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://paysimple.com/blog
- group: operate
  title: ''
  type: Support
  url: https://paysimple.com/contact
created: '2026-11-15'
description: PaySimple provides integrated payment and billing solutions for small businesses, offering APIs, SDKs, and tools to accept online, in‑person, and mobile payments. Founded in 2006, the SaaS platform supports credit cards, ACH, recurring billing, invoicing, and customer management, all PCI‑compliant. Through its developer portal and comprehensive documentation, partners can embed payments, automate billing, and access webhooks for transaction events, helping businesses streamline operations and grow revenue.
image: https://paysimple.com/wp-content/uploads/2023/02/service-fusion-and-paysimple-1.jpg
json_schemas:
- name: GetCatalogOfferingO5B3F8823253Bb36700Dc3663Response
  property_count: 6
  slug: paysimple-get-catalog-offering-o5-b3-f8823253-bb36700-dc3663-response
- name: GetOrderIdResponse
  property_count: 24
  slug: paysimple-get-order-id-response
- name: GetPsMerchantsResponse
  property_count: 6
  slug: paysimple-get-ps-merchants-response
- name: GetPsWebhookSubscriptionIdResponse
  property_count: 5
  slug: paysimple-get-ps-webhook-subscription-id-response
- name: GetPsWebhookSubscriptionsResponse
  property_count: 6
  slug: paysimple-get-ps-webhook-subscriptions-response
- name: PostCatalogOfferingRequest
  property_count: 7
  slug: paysimple-post-catalog-offering-request
jsonld:
- class_count: 21
  name: Paysimple Context
  property_count: 64
  slug: paysimple-context
layout: provider
modified: '2026-11-15'
name: PaySimple
nav: Providers
network: true
overview: 'PaySimple is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Billing, Software-as-a-Service, and Small Business.


  The PaySimple catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PaySimple''s developer surface includes sandbox, authentication, pricing, getting-started guide, documentation, API reference, engineering blog, and 20 more developer resources.'
plans:
- name: PaySimple Plans Pricing
  plan_count: 1
  slug: paysimple-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: PaySimple Rate Limits
  slug: paysimple-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PaySimple API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: paysimple-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 19.5
      score: 30.0
      weight: 0.15
    base: 41.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PaySimple Authentication
  slug: paysimple-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PaySimple Domain Security
  slug: paysimple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paysimple
tags:
- Company
- Payments
- Billing
- Software-as-a-Service
- Small Business
website: https://paysimple.com/
---
