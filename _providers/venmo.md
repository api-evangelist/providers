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
  band: human-only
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
    error_semantics: false
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: PayPal
  type: ParentCompany
  url: https://www.paypal.com/
- group: design
  title: ''
  type: Webhooks
  url: https://developer.paypal.com/api/rest/webhooks/
- group: operate
  title: ''
  type: DeprecationPolicy
  url: https://developer.paypal.com/braintree/docs/guides/client-sdk/deprecation-policy/
- group: build
  title: ''
  type: SDKs
  url: https://developer.paypal.com/sdk/ios/
- group: start
  title: ''
  type: Signup
  url: https://account.venmo.com/signup
- group: company
  title: ''
  type: Website
  url: https://www.venmo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.paypal.com/braintree/docs/guides/venmo/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paypal.com/braintree/docs/guides/venmo/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.paypal.com/braintree/graphql/integration_guides/venmo/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.venmo.com/cs/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://venmo.com/legal/us-user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venmo.com/legal/us-privacy-policy
- group: auth
  href: https://artifacts.apis.io/venmo/security/venmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venmo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/venmo/security/venmo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/venmo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/venmo/security/venmo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/venmo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/venmo/security/venmo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/venmo-trust-center.yml
- group: design
  href: https://artifacts.apis.io/venmo/conformance/venmo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/venmo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/venmo/conformance/venmo-conformance.yml
  title: ''
  type: Compliance
  url: conformance/venmo-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/venmo/terms/venmo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/venmo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/venmo/privacy/venmo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/venmo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/venmo/eligibility/venmo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/venmo-eligibility.yml
created: '2026-07-17'
description: Venmo is a US mobile payments service owned by PayPal that lets people send, receive, and split money with friends, pay approved businesses, and hold a balance backed by a debit and credit card. For developers, Venmo does not publish a standalone first-party public API; the historical developer.venmo.com OAuth API is no longer offered to new developers. Instead, "Pay with Venmo" is exposed to US merchants through PayPal Braintree via its GraphQL API and the Android, iOS, and JavaScript SDKs, with webhooks and a Braintree sandbox for testing. Venmo's compliance and vulnerability-disclosure posture is inherited from PayPal (Level 1 PCI DSS, SOC 2 Type 2, PayPal Bug Bounty on HackerOne).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/venmo.png
layout: provider
modified: '2026-07-21'
name: Venmo
nav: Providers
network: true
overview: 'Venmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Payments, Fintech, and Mobile Payments.


  Venmo''s developer surface includes signup flow, documentation, API reference, and 18 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    base: 28.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 30.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/venmo/venmo-2026-09-02T165642.png
security:
- kind: domain-security
  name: Venmo Domain Security
  slug: venmo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Venmo Vulnerability Disclosure
  slug: venmo-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Venmo Trust Center
  slug: venmo-trust-center
  summary_line: PCI DSS, SOC 2 Type 2
slug: venmo
tags:
- Company
- Consumer
- Payments
- Fintech
- Mobile Payments
- P2P Payments
- Money Transfer
- Digital Wallet
website: https://www.venmo.com
---
