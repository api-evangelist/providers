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
  url: https://bippit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://bippit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://bippit.com/blog
- group: operate
  title: ''
  type: Support
  url: https://bippit.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bippit.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bippit.com/termsandconditions
- group: start
  title: ''
  type: Login
  url: https://portal.bippit.com/login
- group: auth
  title: ''
  type: Compliance
  url: https://bippit.com/security
- group: auth
  href: https://artifacts.apis.io/bippit/security/bippit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bippit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bippit/terms/bippit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bippit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bippit/privacy/bippit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bippit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bippit/compliance/bippit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bippit-compliance.yml
- group: other
  href: https://artifacts.apis.io/bippit/eligibility/bippit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bippit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bippit/ai-preferences/bippit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bippit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bippit/data-license/bippit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bippit-data-license.yml
created: '2026-07-17'
description: Bippit is a UK-based financial wellbeing platform that gives every employee access to personal, qualified financial coaching alongside AI-powered guidance available 24/7, planning and budgeting tools, payroll savings, and educational content and webinars. Sold to employers as a workplace benefit, it also provides organisations with aggregate financial-wellbeing insights and analytics. Bippit is FCA-regulated (No. 845814), ICO-registered (No. ZA533579), ISO 27001:2022 certified, and GDPR / UK DPA 2018 compliant, with data stored in the EEA. Backed by Techstars. Bippit publishes no public developer API, SDKs, or developer portal; this profile captures its public web and compliance surface.
image: https://cdn.prod.website-files.com/6674330afae43ceeef0ca6b2/66f1542d6464a514f1c59364_b243736b11b940dc87d21f1441160055_LinkedIn-product.jpg
layout: provider
modified: '2026-07-18'
name: Bippit
nav: Providers
network: true
overview: 'Bippit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Wellbeing, Fintech, Employee Benefits, and Financial Coaching.


  Bippit''s developer surface includes pricing, engineering blog, support, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bippit/bippit-2026-07-25T203103.png
security:
- kind: domain-security
  name: Bippit Domain Security
  slug: bippit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bippit
tags:
- Company
- Financial Wellbeing
- Fintech
- Employee Benefits
- Financial Coaching
- Human Resources
- Financial Planning
- AI Coaching
website: https://bippit.com/
---
