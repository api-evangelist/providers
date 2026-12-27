---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Paidy Agentic Access
  operation_count: 11
  slug: paidy-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- description: 'JavaScript-based checkout integration that enables consumers to authenticate with Paidy and authorize payments or create recurring payment tokens directly from the merchant checkout page. Handles the '
  name: Paidy Checkout
  slug: paidy-checkout
- baseURL: https://api.paidy.com
  baseurl_source: declared
  description: Manage payment authorizations, captures, refunds, updates, and closures.
  name: Paidy Payments API
  slug: paidy-payments-api
- baseURL: https://api.paidy.com
  baseurl_source: declared
  description: Manage recurring payment tokens for subscription billing.
  name: Paidy Tokens API
  slug: paidy-tokens-api
artifact_total: 21
collections:
- collection_type: open
  name: Paidy Payments API
  slug: open-paidy-payments-api
- collection_type: open
  name: Paidy Payments Tokens API
  slug: open-paidy-tokens-api
common:
- group: commercial
  href: https://artifacts.apis.io/paidy/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/paidy/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paidy/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://corp.paidy.com/news/
- group: other
  href: https://artifacts.apis.io/paidy/capabilities/paidy-capability-edges.yml
  title: Paidy Business Capability Map
  type: CapabilityMap
  url: capabilities/paidy-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.paidy.com/
- group: agent
  href: https://artifacts.apis.io/paidy/agentic-access/paidy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paidy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paidy/security/paidy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paidy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paidy/authentication/paidy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paidy-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://paidy.com/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://paidy.com/docs/api/en/
- group: other
  title: ''
  type: Merchant Dashboard
  url: https://merchant.paidy.com/
- group: design
  title: ''
  type: Webhooks
  url: https://paidy.com/docs/en/webhook.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://paidy.com/docs/en/updates.html
- group: design
  title: ''
  type: Testing
  url: https://paidy.com/docs/en/testing.html
- group: operate
  title: ''
  type: Status
  url: https://paidy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paidy.com/merchant/
- group: commercial
  href: https://artifacts.apis.io/paidy/terms/paidy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paidy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paidy/eligibility/paidy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paidy-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://paidy.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Paidy is a Japanese buy now, pay later (BNPL) and digital payment service that enables Japanese consumers to make purchases and pay later via monthly consolidated billing. Merchants integrate Paidy Checkout (JavaScript) and the Paidy REST API to accept deferred payments, manage authorizations, capture funds, issue refunds, and handle recurring payments via stored tokens.
examples:
- key_count: 1
  name: Capture Payment
  slug: capture-payment
- key_count: 8
  name: Create Payment
  slug: create-payment
- key_count: 16
  name: Payment Response
  slug: payment-response
- key_count: 4
  name: Refund Payment
  slug: refund-payment
- key_count: 2
  name: Suspend Token
  slug: suspend-token
- key_count: 16
  name: Token Response
  slug: token-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paidy.png
json_schemas:
- name: Payment
  property_count: 16
  slug: payment
- name: Token
  property_count: 16
  slug: token
jsonld:
- class_count: 55
  name: context Context
  property_count: 6
  slug: context
layout: provider
modified: '2026-10-06'
name: Paidy
nav: Providers
network: true
overview: 'Paidy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Payments API, Tokens API, and 1 more. Tagged areas include Buy Now Pay Later, Payments, Japan, Checkout, and Deferred Payments.


  The Paidy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paidy''s developer surface includes engineering blog, authentication, documentation, API reference, changelog, status page, and 14 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 15
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Paidy — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: paidy-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 59.1
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paidy/paidy-2026-06-20T191326.png
security:
- kind: authentication
  name: Paidy Authentication
  slug: paidy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paidy Domain Security
  slug: paidy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paidy
tags:
- Buy Now Pay Later
- Payments
- Japan
- Checkout
- Deferred Payments
- Recurring Payments
- Tokens
website: https://www.paidy.com/
---
