---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Safer, simpler global payments for marketplaces, platforms and banks — compliant by design.
  name: LiquidTrust API
  slug: liquidtrust-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/goliquid-io/plans/goliquid-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goliquid-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goliquid-io/changelog/goliquid-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goliquid-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/goliquid-io/conformance/goliquid-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goliquid-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/goliquid-io/hosts/goliquid-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goliquid-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/goliquid-io/vendors/goliquid-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goliquid-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquidtrust.io/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.liquidtrust.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquidtrust.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liquidtrust.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.liquidtrust.io/press
- group: start
  title: ''
  type: Login
  url: https://www.liquidtrust.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.liquidtrust.io/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.liquidtrust.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://liquidtrust.io/blog/hidden-cost-of-poor-onboarding
- group: auth
  href: https://artifacts.apis.io/goliquid-io/security/goliquid-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goliquid-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goliquid.io/
- group: commercial
  href: https://artifacts.apis.io/goliquid-io/terms/goliquid-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goliquid-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goliquid-io/privacy/goliquid-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goliquid-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goliquid-io/compliance/goliquid-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/goliquid-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/goliquid-io/eligibility/goliquid-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goliquid-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/goliquid-io/data-license/goliquid-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goliquid-io-data-license.yml
created: '2026-10-24'
description: LiquidTrust provides Micro Escrow® solutions that enable platforms to hold and release funds based on predefined conditions. It serves marketplaces, banks, and other platform partners that need compliant, global payment flows with built‑in KYC, AML and dispute reduction. The service is offered as a hosted, white‑label, or API integration with a single 1% fee covering trust, compliance, and payouts.
image: https://liquidtrust.io/lt-social-card.png
layout: provider
modified: '2026-10-24'
name: Liquid
nav: Providers
network: true
overview: 'Liquid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Escrow, Marketplace, Platform, and Compliance.


  Liquid''s developer surface includes changelog, pricing, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Liquid Plans Pricing
  plan_count: 2
  slug: goliquid-io-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    base: 28.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goliquid-io/goliquid-io-2026-11-03T132922.png
security:
- kind: domain-security
  name: Liquid Domain Security
  slug: goliquid-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: goliquid-io
tags:
- Payments
- Escrow
- Marketplace
- Platform
- Compliance
- Global Payments
website: https://goliquid.io/
---
