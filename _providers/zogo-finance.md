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
- group: auth
  href: https://artifacts.apis.io/zogo-finance/security/zogo-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zogo-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zogofinance.com/
- group: company
  title: ''
  type: Blog
  url: https://zogo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://zogo.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zogo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zogo.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/zogo-finance/terms/zogo-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zogo-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zogo-finance/privacy/zogo-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zogo-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zogo-finance/eligibility/zogo-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zogo-finance-eligibility.yml
created: '2026-07-17'
description: Zogo Finance is a gamified financial education platform (founded 2018, a Techstars portfolio company) that helps banks, credit unions, and other financial institutions engage and educate their customers. Its library of 1,200+ bite-sized financial literacy modules is delivered to end users through an embeddable, white-label SDK that partners drop into their existing digital banking apps and websites, plus a standalone mobile app and desktop web experience. Users earn redeemable points for completing lessons. Zogo is a B2B/enterprise offering distributed via SDK embed and mobile-banking integrations (Q2, NCR, Jack Henry Banno) rather than a public developer API; as of this pass no public API documentation, OpenAPI specification, or developer portal is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zogo-finance.png
layout: provider
modified: '2026-07-21'
name: Zogo Finance
nav: Providers
network: true
overview: 'Zogo Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Literacy, Financial Education, Fintech, and Gamification.


  Zogo Finance''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zogo-finance/zogo-finance-2026-09-02T171819.png
security:
- kind: domain-security
  name: Zogo Finance Domain Security
  slug: zogo-finance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zogo-finance
tags:
- Company
- Financial Literacy
- Financial Education
- Fintech
- Gamification
- Banking
- Credit Union
- SDK
- EdTech
website: https://zogofinance.com/
---
