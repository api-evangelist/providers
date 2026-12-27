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
- group: agent
  href: https://artifacts.apis.io/healthcare-com/llms/healthcare-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthcare-com-llms.txt
- group: design
  href: https://artifacts.apis.io/healthcare-com/lifecycle/healthcare-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthcare-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/healthcare-com/security/healthcare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthcare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthcare.com/
- group: company
  title: ''
  type: About
  url: https://www.healthcare.com/about-company
- group: operate
  title: ''
  type: Support
  url: https://www.healthcare.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.healthcare.com/health-insurance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthcare.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthcare.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healthcarecom
- group: company
  title: ''
  type: Partners
  url: https://www.healthcare.com/partner-companies
- group: company
  title: ''
  type: Jobs
  url: https://www.healthcare.com/jobs
- group: other
  title: ''
  type: Licensing
  url: https://www.healthcare.com/licensing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/healthcare-com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/healthcareinc
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/HealthCarecom/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/healthcareinc/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/healthcare-com_stock/
- group: commercial
  href: https://artifacts.apis.io/healthcare-com/terms/healthcare-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthcare-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthcare-com/privacy/healthcare-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthcare-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/healthcare-com/eligibility/healthcare-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/healthcare-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/healthcare-com/ai-preferences/healthcare-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/healthcare-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/healthcare-com/data-license/healthcare-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/healthcare-com-data-license.yml
created: '2026-08-01'
description: Healthcare.com (HealthCare, Inc.) is a privately held, non-government health insurance marketplace and distribution platform founded in 2014. Consumers use healthcare.com to find, compare and enroll in ACA/under-65 individual health plans, Medicare Advantage and Medicare Supplement plans, and specialty coverage; distributors, FMOs, MGAs and agents use its Autopilot machine-learning enrollment acquisition platform, which matches high-intent shoppers to distributor partners with predictive scoring and value-based lead pricing. Its Pivot Health subsidiary develops and markets proprietary short-term medical, fixed indemnity and supplemental gap products with A-rated carriers. Insurance is sold through Healthcare.com Insurance Services, LLC. As of this profiling pass the company publishes no public developer API, developer portal, OpenAPI definition or SDKs.
image: https://static.prd.healthcare.com/marketplace/deployments/nova/prod-751c995-30652016670-1/healthcare-logo.svg
layout: provider
modified: '2026-08-01'
name: Healthcare.com
nav: Providers
network: true
overview: 'Healthcare.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Insurance, Healthcare, and Medicare.


  Healthcare.com''s developer surface includes support, engineering blog, and 21 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 13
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
    operational_transparency: 4.8
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthcare-com/healthcare-com-2026-08-07T170028.png
security:
- kind: domain-security
  name: Healthcare.com Domain Security
  slug: healthcare-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: healthcare-com
tags:
- Company
- Health Insurance
- Insurance
- Healthcare
- Medicare
- Insurtech
- Marketplace
- Consumer
- Lead Generation
- Insurance Distribution
website: https://www.healthcare.com/
---
