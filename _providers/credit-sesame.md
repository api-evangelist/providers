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
  url: https://www.creditsesame.com
- group: start
  title: ''
  type: SignUp
  url: https://secured.creditsesame.com/signup?lp=home
- group: start
  title: ''
  type: Login
  url: https://secured.creditsesame.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.creditsesame.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.creditsesame.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.creditsesame.com/sesame-plus-3-bureau-credit-reports/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creditsesame.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creditsesame.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/creditsesame
- group: auth
  href: https://artifacts.apis.io/credit-sesame/security/credit-sesame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-sesame-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/credit-sesame/llms/credit-sesame-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credit-sesame-llms.txt
- group: commercial
  href: https://artifacts.apis.io/credit-sesame/terms/credit-sesame-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credit-sesame-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credit-sesame/privacy/credit-sesame-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credit-sesame-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credit-sesame/eligibility/credit-sesame-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/credit-sesame-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/credit-sesame/data-license/credit-sesame-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/credit-sesame-data-license.yml
created: '2026-07-17'
description: Credit Sesame is a consumer financial health platform that provides free daily credit-score monitoring, credit reports, and personalized recommendations for credit cards, loans, and insurance based on a member's approval likelihood. Members can build credit through everyday debit purchases and upgrade to the Sesame+ premium tier for three-bureau credit reports, advanced credit tools, and identity-theft protection. Credit Sesame operates consumer web and mobile applications and, as of this profile, does not publish a public developer API; it is tracked in the API Evangelist network as a company profile backed by Menlo Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/credit-sesame.png
layout: provider
modified: '2026-07-18'
name: Credit Sesame
nav: Providers
network: true
overview: 'Credit Sesame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Finance, Credit Score, Credit Monitoring, and Personal Finance.


  Credit Sesame''s developer surface includes signup flow, support, engineering blog, pricing, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/credit-sesame/credit-sesame-2026-07-25T210724.png
security:
- kind: domain-security
  name: Credit Sesame Domain Security
  slug: credit-sesame-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: credit-sesame
tags:
- Company
- Consumer Finance
- Credit Score
- Credit Monitoring
- Personal Finance
- Fintech
- Identity Protection
- Financial Services
website: https://www.creditsesame.com
---
