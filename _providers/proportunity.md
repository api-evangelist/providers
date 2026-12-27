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
  href: https://artifacts.apis.io/proportunity/security/proportunity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proportunity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proportunity.com/
- group: company
  title: ''
  type: About
  url: https://www.proportunity.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.proportunity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.proportunity.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proportunity.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proportunity.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/proportunity/terms/proportunity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proportunity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proportunity/privacy/proportunity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proportunity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proportunity/eligibility/proportunity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/proportunity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/proportunity/ai-preferences/proportunity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/proportunity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/proportunity/data-license/proportunity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proportunity-data-license.yml
created: '2026-07-17'
description: Proportunity is a London-based proptech/fintech mortgage lender, founded in 2016 by Vadim Toader and Stefan Boronea, that helps first-time buyers get onto the property ladder with a shared-equity loan. The Proportunity Loan supplements a buyer's deposit and can boost purchasing power by up to GBP 150,000, letting buyers secure a home with as little as a 5% deposit on any property on the market (not just new-builds). The company uses machine-learning models to forecast house prices and identify fair-valued homes in high-growth areas to reduce financing risk. Proportunity is authorised and regulated by the UK Financial Conduct Authority (FRN 716565). It was surfaced as a portfolio company of Anthemis and added to the API Evangelist network; enrichment found no public developer/API surface (consumer-facing product only).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proportunity.png
layout: provider
modified: '2026-07-20'
name: Proportunity
nav: Providers
network: true
overview: 'Proportunity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, PropTech, Mortgage, and Real Estate.


  Proportunity''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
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
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proportunity/proportunity-2026-09-02T152205.png
security:
- kind: domain-security
  name: Proportunity Domain Security
  slug: proportunity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: proportunity
tags:
- Company
- Fintech
- PropTech
- Mortgage
- Real Estate
- Lending
- Homeownership
- Machine Learning
- United Kingdom
website: https://www.proportunity.com/
---
