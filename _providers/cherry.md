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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cherry/security/cherry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cherry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cherry/security/cherry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cherry-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://withcherry.com/security
- group: operate
  title: ''
  type: Support
  url: https://withcherry.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withcherry.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withcherry.com/terms
- group: company
  title: ''
  type: Blog
  url: https://withcherry.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://join.withcherry.com/demo-book
- group: start
  title: ''
  type: Login
  url: https://provider.withcherry.com/
- group: company
  title: ''
  type: Website
  url: https://withcherry.com/
- group: commercial
  href: https://artifacts.apis.io/cherry/terms/cherry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cherry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cherry/privacy/cherry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cherry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cherry/eligibility/cherry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cherry-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cherry/data-license/cherry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cherry-data-license.yml
created: '2026-07-17'
description: Cherry is a fintech platform providing point-of-sale patient financing for healthcare and elective-services providers across dental, medical aesthetics, plastic surgery, dermatology, veterinary, and other verticals. Rather than lending directly, Cherry facilitates consumer payment plans through partner lenders, offering Pay-in-4 and longer-term monthly plans (0-35.99% APR), a 60-second application with no hard credit check, upfront provider payout within 2-3 business days, and card-processing services. Cherry states it serves over 60,000 healthcare providers with an approximately 90% approval rate. Cherry is a portfolio company of DCM Ventures. Cherry does not publish a public developer API, developer portal, or OpenAPI at this time; this profile captures its public identity and security posture.
image: https://cdn.prod.website-files.com/681bf1d6f7dea459fe255c59/68252146834983973a92051f_cherry-logo-primary.svg
layout: provider
modified: '2026-07-18'
name: Cherry
nav: Providers
network: true
overview: 'Cherry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Financing, and Point-of-Sale.


  Cherry''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cherry/cherry-2026-07-25T205154.png
security:
- kind: domain-security
  name: Cherry Domain Security
  slug: cherry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cherry Vulnerability Disclosure
  slug: cherry-vulnerability-disclosure
  summary_line: contact published
slug: cherry
tags:
- Company
- Fintech
- Payments
- Financing
- Point-of-Sale
- Patient Financing
- Buy Now Pay Later
- Healthcare
- Lending
website: https://withcherry.com/
---
