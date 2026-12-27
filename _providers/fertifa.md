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
  href: https://artifacts.apis.io/fertifa/security/fertifa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fertifa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fertifa.com
- group: company
  title: ''
  type: Blog
  url: https://www.fertifa.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fertifa.com/payment-plan
- group: operate
  title: ''
  type: Support
  url: https://www.fertifa.com/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fertifa.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fertifa.com/cookie-and-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fertifa
- group: commercial
  href: https://artifacts.apis.io/fertifa/terms/fertifa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fertifa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fertifa/privacy/fertifa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fertifa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fertifa/eligibility/fertifa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fertifa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fertifa/ai-preferences/fertifa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fertifa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fertifa/data-license/fertifa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fertifa-data-license.yml
created: '2026-07-17'
description: Fertifa is Europe's reproductive healthcare benefits provider for employers, giving companies a way to offer fertility, family-forming, women's health, maternity, menopause, men's reproductive health, and neurodiversity support to their employees. The platform pairs an in-house clinical team with education and training, diagnostics and testing, prescriptions and medication delivery, and financing/reimbursement, delivered to staff through a mobile app and to HR teams through enterprise and SME plans. Fertifa is London-based, backed by Speedinvest, and works with employers including Lululemon, Meta, Bain Capital, and Virgin. No public developer API or OpenAPI surface is currently published; this profile captures the company's public web, legal, and support properties.
image: https://cdn.prod.website-files.com/64fece60033643f046fc512e/67a22166fac526b51ec03852_OG%20-%20Home.png
layout: provider
modified: '2026-07-19'
name: Fertifa
nav: Providers
network: true
overview: 'Fertifa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fertility, Reproductive Health, Employee Benefits, and Healthcare.


  Fertifa''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fertifa/fertifa-2026-07-25T214348.png
security:
- kind: domain-security
  name: Fertifa Domain Security
  slug: fertifa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fertifa
tags:
- Company
- Fertility
- Reproductive Health
- Employee Benefits
- Healthcare
- Femtech
- Human Resources
- Menopause
- Family Forming
- Digital Health
website: https://www.fertifa.com
---
