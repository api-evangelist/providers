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
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Recvd API provides access to products, sales, subscriptions and usage data for merchants.
  name: Recvd API
  slug: recvd-api
- baseURL: https://recvd.co/api/v1
  baseurl_source: declared
  description: 'A business reads its own products, sales and subscriptions with an API key from the Developers page of the Recvd app, and with a key made to write does what it can do in the app: add a product, refund'
  name: Recvd API API
  slug: recvd-api-api
artifact_total: 13
asyncapis:
- description: ''
  name: Recvd Co Webhooks
  slug: recvd-co-webhooks
common:
- group: design
  href: https://artifacts.apis.io/recvd-co/rules/recvd-co-rules.yml
  title: ''
  type: Spectral
  url: rules/recvd-co-rules.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/json-ld/recvd-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recvd-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/recvd-co/vocabulary/recvd-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recvd-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/asyncapi/recvd-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recvd-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/data-model/recvd-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recvd-co-data-model.yml
- group: operate
  href: https://artifacts.apis.io/recvd-co/changelog/recvd-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/recvd-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/conventions/recvd-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recvd-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/conventions/recvd-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recvd-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/errors/recvd-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recvd-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recvd-co/conformance/recvd-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recvd-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recvd-co/llms/recvd-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recvd-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/recvd-co/well-known/recvd-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/recvd-co-security.txt
- group: agent
  href: https://artifacts.apis.io/recvd-co/well-known/recvd-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recvd-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/recvd-co/hosts/recvd-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recvd-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/recvd-co/vendors/recvd-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recvd-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recvd.co/terms
- group: auth
  title: ''
  type: Security
  url: https://recvd.co/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recvd.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://recvd.co/pricing
- group: start
  title: ''
  type: Login
  url: https://recvd.co/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://recvd.co/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://recvd.co/docs
- group: auth
  href: https://artifacts.apis.io/recvd-co/security/recvd-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recvd-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recvd-co/security/recvd-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recvd-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recvd.co
- group: docs
  title: ''
  type: Documentation
  url: https://recvd.co/openapi.json
created: '2026-12-14'
description: Recvd is a merchant of record for companies that sell AI APIs. It handles billing, subscription, usage‑based charges and payouts, taking a small fee per transaction. The service acts as the seller on receipts, simplifying payment processing for AI providers and offering transparent pricing and settlement.
image: https://recvd.co/opengraph-image.png
json_schemas:
- name: Dispute
  property_count: 17
  slug: recvd-co-dispute
- name: PortalSubscription
  property_count: 26
  slug: recvd-co-portal-subscription
- name: ProductCreate
  property_count: 19
  slug: recvd-co-product-create
- name: Product
  property_count: 20
  slug: recvd-co-product
- name: Sale
  property_count: 33
  slug: recvd-co-sale
- name: Subscription
  property_count: 18
  slug: recvd-co-subscription
jsonld:
- class_count: 58
  name: Recvd Co Context
  property_count: 145
  slug: recvd-co-context
layout: provider
modified: '2026-12-14'
name: Recvd
nav: Providers
network: true
overview: 'Recvd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Merchants, Billing, Artificial Intelligence, and Payments.


  The Recvd catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recvd''s developer surface includes changelog, pricing, API reference, documentation, and 22 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Recvd API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: recvd-co-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 19.5
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Recvd Domain Security
  slug: recvd-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Recvd Vulnerability Disclosure
  slug: recvd-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: recvd-co
tags:
- Company
- Merchants
- Billing
- Artificial Intelligence
- Payments
website: https://recvd.co
---
