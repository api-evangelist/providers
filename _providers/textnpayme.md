---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://textnpayme.com
- group: company
  title: ''
  type: About
  url: https://textnpayme.com/about.html
- group: operate
  title: ''
  type: Contact
  url: https://textnpayme.com/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://textnpayme.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/textnpayme/security/textnpayme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textnpayme-domain-security.yml
- group: other
  href: https://artifacts.apis.io/textnpayme/privacy/textnpayme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/textnpayme-privacy-policy.yml
created: '2026-07-17'
description: Text'nPayMe is an award-winning B2B fintech company, established in Armenia and incorporated in the USA in 2022, that builds embedded payment solutions for banks, fintechs, telecoms, and online shops. Its two core products are a Payment Keyboard SDK, which embeds send-money transactions directly inside 150+ messaging, social, and gaming apps via a payment keyboard for iOS, Android, and a Chrome extension, and a Payment Gateway Hub for transaction routing, reconciliation, and reporting. The company markets an "Apex Security Layer" with proprietary encryption and risk management, supports cross-border payments, and joined the 500 Global accelerator after winning the Entrepreneurship World Cup 2022 National Finals. The SDK is delivered to enterprise customers through direct integration engagements rather than a public self-serve developer portal, so no public API specification, developer documentation, or client packages are currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/textnpayme.png
layout: provider
modified: '2026-07-21'
name: Text'nPayMe
nav: Providers
network: true
overview: Text'nPayMe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Embedded Payments, and Payment Gateway.
random_paper: 23
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/textnpayme/textnpayme-2026-09-02T163301.png
security:
- kind: domain-security
  name: Text'nPayMe Domain Security
  slug: textnpayme-domain-security
  summary_line: TLSv1.3
slug: textnpayme
tags:
- Company
- Payments
- Fintech
- Embedded Payments
- Payment Gateway
- SDK
- Mobile Payments
- Banking
- Cross-Border Payments
website: https://textnpayme.com
---
