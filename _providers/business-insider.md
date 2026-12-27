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
  type: Blog
  url: https://www.businessinsider.com/tech
- group: company
  title: ''
  type: BlogRSS
  url: https://feeds.businessinsider.com/custom/all
- group: company
  title: ''
  type: Website
  url: https://www.businessinsider.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.businessinsider.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.businessinsider.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/business-insider/security/business-insider-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/business-insider-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/business-insider/terms/business-insider-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/business-insider-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/business-insider/privacy/business-insider-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/business-insider-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/business-insider/eligibility/business-insider-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/business-insider-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/business-insider/ai-preferences/business-insider-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/business-insider-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/business-insider/data-license/business-insider-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/business-insider-data-license.yml
created: '2026-07-17'
description: Business Insider is a global business and financial news media company founded in 2007 and headquartered in New York City, operating as part of Axel Springer. It publishes fast-paced coverage of markets, technology, finance, the economy, retail, media, and careers across its flagship Business Insider brand and verticals such as Markets Insider. The organization was surfaced in the API Evangelist network as a portfolio company of the venture firm IVP. It operates consumer news properties and content syndication feeds rather than a public developer API program, so this profile tracks its public web presence and domain security posture rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/business-insider.png
layout: provider
modified: '2026-10-06'
name: Business Insider
nav: Providers
network: true
overview: 'Business Insider is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, News, Business, and Finance.


  Business Insider''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/business-insider/business-insider-2026-07-25T204115.png
security:
- kind: domain-security
  name: Business Insider Domain Security
  slug: business-insider-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: business-insider
tags:
- Company
- Media
- News
- Business
- Finance
- Technology
- Publishing
website: https://www.businessinsider.com
---
