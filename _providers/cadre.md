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
  href: https://artifacts.apis.io/cadre/security/cadre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cadre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cadre.com
- group: start
  title: ''
  type: Login
  url: https://cadre.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cadre.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cadre.com/privacy-and-cookies
- group: commercial
  href: https://artifacts.apis.io/cadre/terms/cadre-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cadre-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cadre/privacy/cadre-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cadre-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cadre/eligibility/cadre-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cadre-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cadre/ai-preferences/cadre-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cadre-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cadre/data-license/cadre-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cadre-data-license.yml
created: '2026-07-17'
description: Cadre is a New York-based, technology-driven investment platform that gives individual and institutional investors access to private-market alternatives, historically centered on institutional-quality commercial real estate. Founded in 2014 and backed by investors including Andreessen Horowitz, Thrive Capital, and Slow Ventures, Cadre now operates in partnership with Willow Wealth (Willow Wealth Markets LLC, a FINRA/SIPC broker-dealer formerly known as RealCadre LLC, and Willow Asset Management LLC, an SEC-registered investment adviser) to offer diversified private-market funds alongside traditional stocks and bonds. This is a company profile in the API Evangelist network; Cadre does not currently publish a public API, developer portal, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cadre.png
layout: provider
modified: '2026-07-18'
name: Cadre
nav: Providers
network: true
overview: Cadre is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment, Real Estate, and Private Markets.
random_paper: 31
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/cadre/cadre-2026-07-25T204210.png
security:
- kind: domain-security
  name: Cadre Domain Security
  slug: cadre-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cadre
tags:
- Company
- Fintech
- Investment
- Real Estate
- Private Markets
- Wealth Management
- Alternative Investments
website: https://cadre.com
---
