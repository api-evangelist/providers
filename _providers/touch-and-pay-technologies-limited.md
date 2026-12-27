---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    rate_limit_signal: documented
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
- description: Touch and Pay's hosted payment checkout, embedded in merchant web pages through the TAPPaymentPop JavaScript library (npm tap-payment-popupjs) or the TAP-Payment-PHP wrapper. A merchant passes its TAP
  name: TAP Payment Checkout
  slug: tap-payment-checkout
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/components/touch-and-pay-technologies-limited-components.yml
  title: ''
  type: Components
  url: components/touch-and-pay-technologies-limited-components.yml
- group: operate
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/changelog/touch-and-pay-technologies-limited-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/touch-and-pay-technologies-limited-changelog.yml
- group: design
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/conventions/touch-and-pay-technologies-limited-conventions.yml
  title: ''
  type: Conventions
  url: conventions/touch-and-pay-technologies-limited-conventions.yml
- group: start
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/sandbox/touch-and-pay-technologies-limited-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/touch-and-pay-technologies-limited-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/lifecycle/touch-and-pay-technologies-limited-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/touch-and-pay-technologies-limited-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/lifecycle/touch-and-pay-technologies-limited-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/touch-and-pay-technologies-limited-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/conformance/touch-and-pay-technologies-limited-conformance.yml
  title: ''
  type: Conformance
  url: conformance/touch-and-pay-technologies-limited-conformance.yml
- group: other
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/hosts/touch-and-pay-technologies-limited-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/touch-and-pay-technologies-limited-hosts.yml
- group: build
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/packages/touch-and-pay-technologies-limited-packages.yml
  title: ''
  type: SDKs
  url: packages/touch-and-pay-technologies-limited-packages.yml
- group: build
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/packages/touch-and-pay-technologies-limited-packages.yml
  title: ''
  type: Packages
  url: packages/touch-and-pay-technologies-limited-packages.yml
- group: auth
  href: https://artifacts.apis.io/touch-and-pay-technologies-limited/security/touch-and-pay-technologies-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touch-and-pay-technologies-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://touchandpay.me/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TouchAndPay-Technologies
- group: operate
  title: ''
  type: Support
  url: https://touchandpay.me/resources/faqs
- group: company
  title: ''
  type: Blog
  url: https://touchandpay.me/resources/blog
- group: company
  title: ''
  type: Newsroom
  url: https://touchandpay.me/resources/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://touchandpay.me/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://touchandpay.me/legal/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://touchandpay.me/legal/privacy
created: '2026-12-24'
description: Touch and Pay (TAP; legal entity Touch and Pay Technologies Limited, Lagos, Nigeria) builds offline-capable NFC contactless payment infrastructure for micro-transactions in Africa, including the Cowry card and app used on the Lagos State mass transit system, POS devices for merchants, and revenue-collection solutions for government agencies and schools. For developers it publishes a client-side checkout library (TAPPaymentPop) that opens a hosted payment checkout in an iframe, plus a PHP SDK wrapper; no public server-side REST API or API reference is published.
image: https://touchandpay.me/logo%203.svg
layout: provider
modified: '2026-12-24'
name: Touch and Pay
nav: Providers
network: true
overview: 'Touch and Pay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Contactless Payments, NFC, and Transit.


  Touch and Pay''s developer surface includes changelog, sandbox, support, engineering blog, and 15 more developer resources.'
plans:
- name: Touch and Pay Plans Pricing
  plan_count: 0
  slug: touch-and-pay-technologies-limited-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Touch and Pay Rate Limits
  slug: touch-and-pay-technologies-limited-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 19.5
      score: 17.5
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 26.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Touch and Pay Domain Security
  slug: touch-and-pay-technologies-limited-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: touch-and-pay-technologies-limited
tags:
- Company
- Payments
- Contactless Payments
- NFC
- Transit
- Fintech
- Checkout
- Nigeria
- Africa
website: https://touchandpay.me/
---
