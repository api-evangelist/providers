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
  url: https://www.scripbox.com
- group: company
  title: ''
  type: Blog
  url: https://scripbox.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://scripbox.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scripbox.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scripbox.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://scripbox.com/user/login
- group: operate
  title: ''
  type: Support
  url: https://scripbox.com/contact-us
- group: auth
  href: https://artifacts.apis.io/scripbox/security/scripbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scripbox-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/scripbox/terms/scripbox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scripbox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scripbox/privacy/scripbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scripbox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scripbox/eligibility/scripbox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scripbox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scripbox/ai-preferences/scripbox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scripbox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scripbox/data-license/scripbox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scripbox-data-license.yml
created: '2026-07-17'
description: Scripbox is an Indian direct-to-consumer wealth management and mutual fund investment platform operated by Scripbox Wealth Managers Private Limited. It helps families pursue financial freedom through personalized mutual fund recommendations shaped by expert advisors and data-backed algorithms, offering both regular (commission-based, zero monthly fee) and direct (advisory-fee) plans. The platform bundles portfolio construction and monitoring, financial planning, goal-based investing, tax-saving tools such as its Smart Withdraw algorithm, and multi-channel support. As of this enrichment pass, Scripbox operates purely as a consumer application and publishes no public developer API, developer portal, SDKs, or machine-readable API specifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scripbox.png
layout: provider
modified: '2026-07-21'
name: Scripbox
nav: Providers
network: true
overview: 'Scripbox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Financial Services, Wealth Management, and Mutual Funds.


  Scripbox''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scripbox/scripbox-2026-09-02T154614.png
security:
- kind: domain-security
  name: Scripbox Domain Security
  slug: scripbox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scripbox
tags:
- Company
- Consumer
- Financial Services
- Wealth Management
- Mutual Funds
- Investing
- Fintech
- India
website: https://www.scripbox.com
---
