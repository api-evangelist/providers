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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fraud‑risk and identity‑verification REST API providing device intelligence, email/phone/link risk, promo abuse, and ID verification.
  name: Signet Sentry API
  slug: signet-sentry-api
- baseURL: https://signetsentry.com/
  baseurl_source: declared
  description: The Signet Sentry server API. Every call is made from your server with your secret key (sk_live_... or sk_test_... for the sandbox) as a Bearer token. Browser and app sessions come from the Signet tag
  name: Signet Sentry API Openapi API
  slug: signet-sentry-api-openapi-api
artifact_total: 16
asyncapis:
- description: ''
  name: Signetsentry Com Webhooks
  slug: signetsentry-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/signetsentry-com/plans/signetsentry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signetsentry-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/rules/signetsentry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signetsentry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/json-ld/signetsentry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signetsentry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/signetsentry-com/vocabulary/signetsentry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signetsentry-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/asyncapi/signetsentry-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signetsentry-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/data-model/signetsentry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signetsentry-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/conventions/signetsentry-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/signetsentry-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/conventions/signetsentry-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signetsentry-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/signetsentry-com/authentication/signetsentry-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signetsentry-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/errors/signetsentry-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signetsentry-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signetsentry-com/conformance/signetsentry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signetsentry-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/signetsentry-com/well-known/signetsentry-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signetsentry-com-security.txt
- group: agent
  href: https://artifacts.apis.io/signetsentry-com/well-known/signetsentry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signetsentry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signetsentry-com/hosts/signetsentry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signetsentry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signetsentry-com/vendors/signetsentry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signetsentry-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://signetsentry.com/guide/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://signetsentry.com/status
- group: auth
  title: ''
  type: Security
  url: https://signetsentry.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://signetsentry.com/pricing
- group: start
  title: ''
  type: Login
  url: https://signetsentry.com/login
- group: auth
  href: https://artifacts.apis.io/signetsentry-com/security/signetsentry-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signetsentry-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signetsentry-com/security/signetsentry-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signetsentry-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signetsentry-com/security/signetsentry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signetsentry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signetsentry.com
- group: docs
  title: ''
  type: Documentation
  url: https://signetsentry.com/guide/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://signetsentry.com/openapi/v1.json
- group: start
  title: ''
  type: GettingStarted
  url: https://signetsentry.com/guide/quickstart
- group: operate
  title: ''
  type: Support
  url: https://signetsentry.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signetsentry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signetsentry.com/privacy
created: '2026-12-06'
description: Signet provides a fraud‑risk and identity‑verification platform that scores device, email, phone, link and transaction risk in real time. It offers a REST API with sandbox keys and fixed test sessions (test_allow, test_review, test_deny) for developers to evaluate decisions. The service includes device intelligence via a browser tag, ID verification with age estimation and sanctions checks, and payment protection tools. Free tier allows 2,500 assessments per month, with paid plans starting at $29 for higher volumes.
image: https://signetsentry.com/images/og/s3-home.jpg?v=1cfcda0df3bf
json_schemas:
- name: CustomerDetail
  property_count: 35
  slug: signetsentry-com-customer-detail
- name: PhotoProofView
  property_count: 23
  slug: signetsentry-com-photo-proof-view
- name: RecoveryView
  property_count: 21
  slug: signetsentry-com-recovery-view
- name: TransactionView
  property_count: 37
  slug: signetsentry-com-transaction-view
- name: VerificationView
  property_count: 45
  slug: signetsentry-com-verification-view
- name: WorkflowSessionView
  property_count: 27
  slug: signetsentry-com-workflow-session-view
jsonld:
- class_count: 120
  name: Signetsentry Com Context
  property_count: 391
  slug: signetsentry-com-context
layout: provider
modified: '2026-12-06'
name: Signet
nav: Providers
network: true
overview: 'Signet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Sentry API Openapi API, and 1 more. Tagged areas include Company, Fraud Prevention, Identity Verification, Device Intelligence, and Payments.


  The Signet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Signet''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
plans:
- name: Signet Plans Pricing
  plan_count: 5
  slug: signetsentry-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Signet API Rules
  rule_count: 48
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 13
  slug: signetsentry-com-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.5
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Signet Authentication
  slug: signetsentry-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Signet Domain Security
  slug: signetsentry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Signet Vulnerability Disclosure
  slug: signetsentry-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Signet Trust Center
  slug: signetsentry-com-trust-center
  summary_line: trust center published
slug: signetsentry-com
tags:
- Company
- Fraud Prevention
- Identity Verification
- Device Intelligence
- Payments
website: https://signetsentry.com
---
