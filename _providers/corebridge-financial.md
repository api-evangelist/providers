---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
collections:
- collection_type: open
  name: Corebridge Financial API
  slug: open-corebridgefinancial
common:
- group: commercial
  href: https://artifacts.apis.io/corebridge-financial/plans/corebridge-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corebridge-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corebridge-financial/rate-limits/corebridge-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corebridge-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corebridge-financial/finops/corebridge-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/corebridge-financial-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.corebridgefinancial.com/newsroom
- group: auth
  href: https://artifacts.apis.io/corebridge-financial/security/corebridge-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corebridge-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corebridgefinancial.com
- group: other
  title: ''
  type: WhoWeAre
  url: https://www.corebridgefinancial.com/who-we-are
- group: other
  title: ''
  type: InnovativeTechnology
  url: https://www.corebridgefinancial.com/innovativetechnology
- group: other
  title: ''
  type: RetirementServices
  url: https://www.corebridgefinancial.com/rs
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.corebridgefinancial.com/
- group: company
  title: ''
  type: News
  url: https://investors.corebridgefinancial.com/news-and-events/news-releases
- group: company
  title: ''
  type: Careers
  url: https://www.corebridgefinancial.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corebridgefinancial.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corebridgefinancial.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.corebridgefinancial.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corebridge-financial
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/corebridgefin
- group: commercial
  href: https://artifacts.apis.io/corebridge-financial/terms/corebridge-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corebridge-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corebridge-financial/eligibility/corebridge-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corebridge-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corebridge-financial/ai-preferences/corebridge-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corebridge-financial-ai-preferences.yml
created: '2026-03-21'
description: Corebridge Financial (formerly AIG Life and Retirement) is one of the largest and most established retirement and insurance solutions providers in the United States. Spun off from AIG in September 2022 in the largest IPO of that year, Corebridge provides retirement solutions, life insurance, fixed and variable annuities, and institutional products. The company is a leading retirement plan provider for K-12 schools, healthcare, government, higher education, and other not-for-profit institutions. Corebridge Financial does not currently publish a public developer API; participant and plan sponsor access is provided through dedicated portals.
finops:
- has_sources: false
  method: generated
  name: Corebridge Financial Finops
  primary_unit: request
  service_category: API
  slug: corebridge-financial-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corebridge-financial.png
layout: provider
modified: '2026-10-06'
name: Corebridge Financial
nav: Providers
network: true
overview: 'Corebridge Financial publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include AIG, Annuities, Financial Services, Fortune 500, and Insurance.


  Corebridge Financial''s developer surface includes engineering blog, product news, and 18 more developer resources.'
plans:
- name: Corebridge Financial Plans Pricing
  plan_count: 3
  slug: corebridge-financial-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Corebridge Financial Rate Limits
  slug: corebridge-financial-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 16.6
      score: 6.3
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 7.1
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/corebridge-financial/corebridge-financial-2026-06-20T175023.png
security:
- kind: domain-security
  name: Corebridge Financial Domain Security
  slug: corebridge-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corebridge-financial
tags:
- AIG
- Annuities
- Financial Services
- Fortune 500
- Insurance
- K-12
- Life Insurance
- Retirement
- Variable Annuities
website: https://www.corebridgefinancial.com
---
