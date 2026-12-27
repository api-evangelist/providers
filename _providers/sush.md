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
api_count: 1
apis:
- description: Integration API for synchronizing Stripe data with QuickBooks as described in the help documentation.
  name: Sush API
  slug: sush-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/sush/hosts/sush-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sush-hosts.yml
- group: other
  href: https://artifacts.apis.io/sush/vendors/sush-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sush-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://sush.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sush.io/article/62-i-made-a-mistake-during-setup-of-the-automation-can-i-edit-or-change-my-settings
- group: auth
  href: https://artifacts.apis.io/sush/security/sush-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sush-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sush/security/sush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sush-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sush.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sush.io/
- group: company
  title: ''
  type: Blog
  url: https://sush.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sush.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sush.io/terms
- group: commercial
  href: https://artifacts.apis.io/sush/terms/sush-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sush-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sush/privacy/sush-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sush-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sush/eligibility/sush-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sush-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sush/data-license/sush-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sush-data-license.yml
coverage:
  checked: '2026-10-21'
  detail: Help documentation provides guides but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 0
    url: https://help.sush.io/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Sush.io provides a seamless integration platform that synchronizes Stripe transaction data with QuickBooks accounting software. By automating the transfer of payouts, fees, refunds, taxes, and class tracking, it eliminates manual bookkeeping, reduces errors, and saves businesses time and money. The service offers a flat monthly pricing model with unlimited transactions, supporting additional integrations like Etsy and Braintree, and is an official Intuit App Partner listed on the QuickBooks App Store since 2014.
image: https://sush.io/og-image.png
layout: provider
modified: '2026-10-21'
name: Sush.io
nav: Providers
network: true
overview: 'Sush.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Accounting, Integration, Software-as-a-Service, and Automation.


  Sush.io''s developer surface includes getting-started guide, documentation, engineering blog, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sush/sush-2026-11-03T144115.png
security:
- kind: domain-security
  name: Sush.io Domain Security
  slug: sush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sush.io Vulnerability Disclosure
  slug: sush-vulnerability-disclosure
  summary_line: no policy recorded
slug: sush
tags:
- Finance
- Accounting
- Integration
- Software-as-a-Service
- Automation
- Payments
website: https://sush.io/
---
