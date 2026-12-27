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
  href: https://artifacts.apis.io/aboon/security/aboon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aboon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aboon.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.aboon.com/
- group: start
  title: ''
  type: Login
  url: https://app.aboon.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aboon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aboon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aboon.com/privacy
- group: commercial
  href: https://artifacts.apis.io/aboon/terms/aboon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aboon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aboon/privacy/aboon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aboon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aboon/compliance/aboon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aboon-compliance.yml
- group: other
  href: https://artifacts.apis.io/aboon/eligibility/aboon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aboon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aboon/ai-preferences/aboon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aboon-ai-preferences.yml
created: '2026-07-17'
description: Aboon is a digital 401(k) retirement-plan platform and third-party administrator (TPA) that helps financial advisors and employers design, launch, and manage workplace retirement plans. It pairs AI-powered workflows with dedicated human plan consultants to generate customized 401(k) proposals in minutes, streamline recordkeeper onboarding, handle digital plan contracting and census intake, and run ongoing compliance testing and Form 3(16) administration. Aboon markets partnerships with major recordkeepers (American Funds, Empower, John Hancock, and others) and serves a network of advisors nationwide. It is a fintech company backed by Bain Capital Ventures. No public developer/API surface has been identified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aboon.png
layout: provider
modified: '2026-07-17'
name: Aboon
nav: Providers
network: true
overview: 'Aboon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Retirement, 401k, and Wealth Management.


  Aboon''s developer surface includes signup flow and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aboon/aboon-2026-07-25T181405.png
security:
- kind: domain-security
  name: Aboon Domain Security
  slug: aboon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aboon
tags:
- Company
- Fintech
- Retirement
- 401k
- Wealth Management
- Financial Services
- TPA
- Recordkeeping
website: https://www.aboon.com/
---
