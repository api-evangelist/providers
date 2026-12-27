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
- group: company
  title: ''
  type: Website
  url: https://www.cancapital.com
- group: company
  title: ''
  type: About
  url: https://www.cancapital.com/WhoWeAre
- group: company
  title: ''
  type: Blog
  url: https://www.cancapital.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cancapital.com/ContactUs
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.cancapital.com/FAQs
- group: start
  title: ''
  type: SignUp
  url: https://applynow.cancapital.com/
- group: start
  title: ''
  type: Login
  url: https://myportal.cancapital.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cancapital.com/Policy/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cancapital.com/Policy/can-capital-privacy-policy/
- group: auth
  href: https://artifacts.apis.io/can-capital/security/can-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/can-capital-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/can-capital/terms/can-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/can-capital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/can-capital/privacy/can-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/can-capital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/can-capital/eligibility/can-capital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/can-capital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/can-capital/ai-preferences/can-capital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/can-capital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/can-capital/data-license/can-capital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/can-capital-data-license.yml
created: '2026-07-17'
description: CAN Capital is a small business financing company that provides short-term working capital loans, equipment financing, and ecommerce loans to small business owners across the United States. One of the earliest alternative small-business lenders, the company has facilitated more than 190,000 funding transactions totaling over $8 billion in working capital, underwriting on business performance and daily/weekly revenue rather than traditional credit criteria. Borrowers apply online, receive fast funding decisions, and manage their accounts through a self-service client portal. Surfaced as a portfolio company of Accel and profiled in the API Evangelist network; CAN Capital publishes a marketing site, application flow, and customer portal but no public developer API or discovery surface at this time.
image: https://www.cancapital.com/wp-content/themes/CANCapital/assets/images/Logo_White.png
layout: provider
modified: '2026-07-18'
name: Can Capital
nav: Providers
network: true
overview: 'Can Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Financial Services, Lending, and Small Business.


  Can Capital''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/can-capital/can-capital-2026-07-25T204317.png
security:
- kind: domain-security
  name: Can Capital Domain Security
  slug: can-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: can-capital
tags:
- Company
- Consumer
- Financial Services
- Lending
- Small Business
- Working Capital
- Merchant Cash Advance
- Fintech
website: https://www.cancapital.com
---
