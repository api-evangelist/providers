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
  url: https://humcapital.com/
- group: company
  title: ''
  type: About
  url: https://humcapital.com/our-story/
- group: start
  title: ''
  type: SignUp
  url: https://icm.humcapital.com/signup
- group: start
  title: ''
  type: Login
  url: https://icm.humcapital.com/login
- group: operate
  title: ''
  type: Support
  url: https://info.humcapital.com/hum-help-center
- group: company
  title: ''
  type: Blog
  url: https://humcapital.com/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humcapital.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humcapital.com/terms-of-service/
- group: auth
  href: https://artifacts.apis.io/hum-capital/security/hum-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hum-capital-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hum-capital/terms/hum-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hum-capital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hum-capital/privacy/hum-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hum-capital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hum-capital/eligibility/hum-capital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hum-capital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hum-capital/ai-preferences/hum-capital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hum-capital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hum-capital/data-license/hum-capital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hum-capital-data-license.yml
created: '2026-07-17'
description: Hum Capital operates an AI-powered funding marketplace that connects growth companies with the right institutional capital. Through its Intelligent Capital Market platform, companies share their financial and operating data once and are matched to a network of 900+ lenders and investors for non-dilutive and structured financing (typically $1M-$50M), while investors receive curated, data-driven deal flow. Hum reports more than $700M in capital deployed across 6,000+ companies. Headquartered in New York, the company operates in the financial services, capital markets, and alternative-financing sector. This API Evangelist profile was surfaced as a portfolio company of Partech and enriched from the company's public web surface; Hum publishes no public developer API, so this entry is identity- and security-focused.
image: https://humcapital.com/wp-content/uploads/2023/01/hum-yoast.jpg
layout: provider
modified: '2026-07-19'
name: Hum Capital
nav: Providers
network: true
overview: 'Hum Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Fintech, and Lending.


  Hum Capital''s developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/hum-capital/hum-capital-2026-07-25T221639.png
security:
- kind: domain-security
  name: Hum Capital Domain Security
  slug: hum-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hum-capital
tags:
- Company
- Financial Services
- Capital Markets
- Fintech
- Lending
- Alternative Financing
- Investment
- Marketplace
website: https://humcapital.com/
---
