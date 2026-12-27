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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/billtrim/security/billtrim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billtrim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billtrim.com
- group: start
  title: ''
  type: SignUp
  url: https://app.billtrim.com/a3register
- group: start
  title: ''
  type: Login
  url: https://app.billtrim.com/a4login
- group: operate
  title: ''
  type: Support
  url: mailto:support@billtrim.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.billtrim.com/privacy-pledge.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.billtrim.com/terms.html
- group: commercial
  href: https://artifacts.apis.io/billtrim/terms/billtrim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billtrim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billtrim/privacy/billtrim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billtrim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billtrim/eligibility/billtrim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billtrim-eligibility.yml
created: '2026-07-17'
description: BillTrim is a consumer bill-management and negotiation service that helps households lower, monitor, and pay their recurring bills. Its team negotiates with providers on the customer's behalf (up to twice a year), watches for price increases before autopay processes, and can pay bills automatically from a connected bank account. BillTrim advertises support for 20,000+ service providers across internet, cable, phone, insurance, and other recurring household expenses. Backed by 500 Global, it operates as a consumer-facing web and mobile application; no public developer API or developer portal is currently published.
image: https://www.billtrim.com/images/webclip.png
layout: provider
modified: '2026-07-18'
name: BillTrim
nav: Providers
network: true
overview: 'BillTrim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bill Negotiation, Bill Management, Personal Finance, and Fintech.


  BillTrim''s developer surface includes signup flow, support, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billtrim/billtrim-2026-07-25T202949.png
security:
- kind: domain-security
  name: BillTrim Domain Security
  slug: billtrim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: billtrim
tags:
- Company
- Bill Negotiation
- Bill Management
- Personal Finance
- Fintech
- Consumer
- Bill Pay
- Savings
website: https://billtrim.com
---
