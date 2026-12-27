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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference discovered on developer portal but no machine-readable contract found.
  name: One Financial Software API
  slug: one-financial-software-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/one-financial-software/llms/one-financial-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-financial-software-llms.txt
- group: agent
  href: https://artifacts.apis.io/one-financial-software/well-known/one-financial-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/one-financial-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/one-financial-software/hosts/one-financial-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/one-financial-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/one-financial-software/vendors/one-financial-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/one-financial-software-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oneinc.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.oneinc.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oneinc.com/
- group: auth
  title: ''
  type: Security
  url: https://www.oneinc.com/solutions/security-compliance/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oneinc.com/privacy?hsLang=en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.oneinc.com/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.oneinc.com/company/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oneinc.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.oneinc.com/inbound-payments/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.oneinc.com/resources/blog
- group: docs
  title: ''
  type: APIReference
  url: https://dev.oneinc.com/inbound-payments/reference/portalone-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.oneinc.com/inbound-payments/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://dev.oneinc.com/
- group: auth
  href: https://artifacts.apis.io/one-financial-software/security/one-financial-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/one-financial-software-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/one-financial-software/security/one-financial-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-financial-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oneinc.com/
created: '2026-12-17'
description: One Inc provides a unified digital payments platform for the insurance industry. It enables insurers to collect premiums and disburse claim payments through services such as PremiumPay® and ClaimsPay®, supporting policyholders, vendors, and service providers with secure, automated processing and reporting.
image: https://www.oneinc.com/hubfs/one-inc-logo%20600x350.png
layout: provider
modified: '2026-12-17'
name: One Financial Software
nav: Providers
network: true
overview: 'One Financial Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Insurance, Claims, Premium, and Vendor Payments.


  One Financial Software''s developer surface includes support, changelog, engineering blog, API reference, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 16.6
      score: 25.4
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: One Financial Software Domain Security
  slug: one-financial-software-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: One Financial Software Vulnerability Disclosure
  slug: one-financial-software-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: one-financial-software
tags:
- Payments
- Insurance
- Claims
- Premium
- Vendor Payments
- Digital Payments
website: https://www.oneinc.com/
---
