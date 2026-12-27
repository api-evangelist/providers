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
  url: https://trdata.com
- group: company
  title: ''
  type: About
  url: https://trdata.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://trdata.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://trdata.com/signin/?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trdata.com/terms-of-service-2/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trdata.com/privacy-policy-2/
- group: operate
  title: ''
  type: Support
  url: https://trdata.com/contact-us/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trdata
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TRDATA.platform
- group: auth
  href: https://artifacts.apis.io/trdata/security/trdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trdata-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trdata/terms/trdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trdata/privacy/trdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trdata-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/trdata/data-license/trdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trdata-data-license.yml
created: '2026-07-17'
description: TRDATA (TRDATA Technology Limited) is a real-time financial information and communication platform for professional traders, aggregating over-the-counter (OTC) quotes, prices, news, and analytics from market makers across fragmented fixed-income and emerging-market instruments. It covers Ukrainian, CEEMEA, and global bonds, currencies, commodities, and derivatives from local and international data providers, and bundles analytics tools such as a Bond Calculator, Bond Calendar, Swap Curves, real-time asset charts, and a TRDATA Excel add-in. More than 800 institutions -- including Societe Generale, UniCredit, Raiffeisen, BNP Paribas, Barclays, Deutsche Bank, and Commerzbank -- use the platform to read and exchange market information. TRDATA is backed by 500 Global. As of this profile the company publishes no public developer API, SDKs, or documentation surface; access is via registration and the hosted platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trdata.png
layout: provider
modified: '2026-07-21'
name: TRDATA
nav: Providers
network: true
overview: 'TRDATA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Market Data, Fixed Income, and OTC Markets.


  TRDATA''s developer surface includes pricing, signup flow, support, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trdata/trdata-2026-09-02T164154.png
security:
- kind: domain-security
  name: TRDATA Domain Security
  slug: trdata-domain-security
  summary_line: TLSv1.2 · HSTS
slug: trdata
tags:
- Company
- Financial Services
- Market Data
- Fixed Income
- OTC Markets
- Trading
- News
- Analytics
- Emerging Markets
- Bonds
website: https://trdata.com
---
