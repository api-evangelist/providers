---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.applepiecapital.com
- group: company
  title: ''
  type: Blog
  url: https://www.applepiecapital.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.applepiecapital.com/team#contact
- group: start
  title: ''
  type: SignUp
  url: https://www.applepiecapital.com/get-started
- group: start
  title: ''
  type: Login
  url: https://www.applepiecapital.com/ncino_login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.applepiecapital.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.applepiecapital.com/legal/privacy-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/applepie-capital
- group: auth
  href: https://artifacts.apis.io/applepie-capital/security/applepie-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applepie-capital-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/applepie-capital/terms/applepie-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/applepie-capital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/applepie-capital/privacy/applepie-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/applepie-capital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/applepie-capital/eligibility/applepie-capital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/applepie-capital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/applepie-capital/ai-preferences/applepie-capital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/applepie-capital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/applepie-capital/data-license/applepie-capital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/applepie-capital-data-license.yml
created: '2026-07-17'
description: ApplePie Capital is a San Francisco-based franchise-finance marketplace lender that connects franchisees and franchisors with the capital they need to start, refinance, and grow multi-unit franchise businesses. Founded in 2014 by Denise Thomas, the company operates an online lending platform focused exclusively on franchising, offering conventional term loans, SBA loans, refinancing, equipment financing, and accounts-receivable financing, and partnering with banks such as Fifth Third and providers like LSQ. ApplePie has provided billions in loans across 200+ franchise brand partners. It is backed by QED Investors and is tracked in the API Evangelist network as a fintech company profile; no public API or developer program has been identified as of this enrichment pass.
image: https://cdn.prod.website-files.com/66a3dd877baab2d1ec731a4d/67a5283a45e5bd7a48c827a4_APC-OpenGraph.jpg
layout: provider
modified: '2026-07-17'
name: Applepie Capital
nav: Providers
network: true
overview: 'Applepie Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Franchise Financing, and Small Business Loans.


  Applepie Capital''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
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
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/applepie-capital/applepie-capital-2026-07-25T200831.png
security:
- kind: domain-security
  name: Applepie Capital Domain Security
  slug: applepie-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: applepie-capital
tags:
- Company
- Fintech
- Lending
- Franchise Financing
- Small Business Loans
- Marketplace Lending
website: https://www.applepiecapital.com
---
