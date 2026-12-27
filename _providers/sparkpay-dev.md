---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for SparkPay offering subscription status and other public endpoints.
  name: SparkPay API
  slug: sparkpay-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sparkpay-dev/plans/sparkpay-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkpay-dev-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://sparkpay.dev/terms
- group: auth
  href: https://artifacts.apis.io/sparkpay-dev/authentication/sparkpay-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sparkpay-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/sparkpay-dev/conformance/sparkpay-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparkpay-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sparkpay-dev/llms/sparkpay-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparkpay-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/sparkpay-dev/well-known/sparkpay-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sparkpay-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/sparkpay-dev/well-known/sparkpay-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparkpay-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparkpay-dev/hosts/sparkpay-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkpay-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkpay-dev/vendors/sparkpay-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkpay-dev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://sparkpay.dev/docs/integration
- group: auth
  href: https://artifacts.apis.io/sparkpay-dev/security/sparkpay-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sparkpay-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sparkpay-dev/security/sparkpay-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkpay-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkpay.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://sparkpay.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sparkpay.dev/docs/api
- group: operate
  title: ''
  type: Support
  url: https://sparkpay.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkpay.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkpay.dev/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://sparkpay.dev/pricing
coverage:
  checked: '2026-11-25'
  detail: Documentation provides HTML reference but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are available.
  evidence:
  - status: 200
    url: https://sparkpay.dev/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SparkPay provides a hosted payment integration platform built on Stripe, allowing developers to add checkout, subscriptions, invoices, and webhooks without writing Stripe SDK code. The service offers a typed gating kit, multi‑app support, and AI‑ready MCP server for managing pricing, coupons, and customer data. It targets startups and enterprises seeking quick deployment of payment flows with zero backend code, featuring built-in analytics, referral rewards, and compliance documentation.
image: https://sparkpay.dev/opengraph-image?f6f8fa6cf757e577
layout: provider
modified: '2026-11-25'
name: SparkPay
nav: Providers
network: true
overview: 'SparkPay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Stripe, Hosted, Software-as-a-Service, and Developer Tools.


  SparkPay''s developer surface includes authentication, getting-started guide, documentation, API reference, support, pricing, and 13 more developer resources.'
plans:
- name: SparkPay Plans Pricing
  plan_count: 4
  slug: sparkpay-dev-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SparkPay Authentication
  slug: sparkpay-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SparkPay Domain Security
  slug: sparkpay-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SparkPay Vulnerability Disclosure
  slug: sparkpay-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sparkpay-dev
tags:
- Payments
- Stripe
- Hosted
- Software-as-a-Service
- Developer Tools
website: https://sparkpay.dev/
---
