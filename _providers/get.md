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
  href: https://artifacts.apis.io/get/security/get-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/get-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useget.com
- group: company
  title: ''
  type: Blog
  url: https://useget.com/get-blog
- group: operate
  title: ''
  type: Support
  url: https://useget.com/personal/help/personal-faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useget.com/personal/personal-legal/personal-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useget.com/personal/personal-legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://useget.com/sg/sg-app-download-link-cta
- group: commercial
  href: https://artifacts.apis.io/get/terms/get-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/get-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/get/privacy/get-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/get-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/get/eligibility/get-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/get-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/get/ai-preferences/get-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/get-ai-preferences.yml
created: '2026-07-17'
description: Get (useget.com) is a Singapore-based fintech company offering a mobile banking and financial-literacy platform for children, teens, and their families. The Get app pairs separate kid and parent accounts with prepaid Visa cards, parental spending controls, automated weekly allowances, a chore-based reward system, real-time spending analytics, and savings-goal folders, so young people can practice using real money tools in a safe, supervised environment. Get sells consumer subscription tiers (Get Core and Get Plus) plus a family account, and operates under a Payment Services exemption in Singapore. No public API, developer portal, or machine-readable specification is published at this time; this profile is maintained as a company record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/get.png
layout: provider
modified: '2026-07-19'
name: Get
nav: Providers
network: true
overview: 'Get is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Financial Literacy, and Prepaid Cards.


  Get''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/get/get-2026-07-25T215706.png
security:
- kind: domain-security
  name: Get Domain Security
  slug: get-domain-security
  summary_line: TLSv1.3
slug: get
tags:
- Company
- Fintech
- Banking
- Financial Literacy
- Prepaid Cards
- Family
- Payments
- Singapore
website: https://useget.com
---
