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
- description: Moreta Pay provides payment and money transfer features accessible via its web platform.
  name: Moreta Pay API
  slug: moreta-pay-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/moreta/changelog/moreta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moreta-changelog.yml
- group: agent
  href: https://artifacts.apis.io/moreta/llms/moreta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moreta-llms.txt
- group: other
  href: https://artifacts.apis.io/moreta/hosts/moreta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moreta-hosts.yml
- group: other
  href: https://artifacts.apis.io/moreta/vendors/moreta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moreta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moretapay.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.moretapay.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moretapay.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://moretapay.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://moretapay.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.moretapay.com/
- group: auth
  href: https://artifacts.apis.io/moreta/security/moreta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moreta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moretapay.com
created: '2026-12-22'
description: Moreta provides a global digital wallet that enables users to make QR code payments, send money, request payments, split bills, and pay utilities in 14 countries across Asia, Latin America, and Africa. The service connects to local QR payment networks such as VietQR, PromptPay, Pix, and Zapper, allowing travelers to pay locally without a local bank account. Users can top up the wallet via bank transfers, cards, Apple Pay, Google Pay, or crypto, with fees displayed for each method.
image: https://moretapay.com/brand/og-image.png
layout: provider
modified: '2026-12-22'
name: Moreta
nav: Providers
network: true
overview: 'Moreta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include QR Payments, Digital Wallet, Travel Payments, Local QR Networks, and Money Transfer.


  Moreta''s developer surface includes changelog, support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moreta Domain Security
  slug: moreta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moreta
tags:
- QR Payments
- Digital Wallet
- Travel Payments
- Local QR Networks
- Money Transfer
- Bill Payments
website: https://moretapay.com
---
