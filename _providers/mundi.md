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
  url: https://mundi.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://mundi.io/rss/
- group: company
  title: ''
  type: Website
  url: https://mundi.io/
- group: start
  title: ''
  type: Login
  url: https://customer.mundi.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mundi.io/en/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mundi.io/en/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mundi/security/mundi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mundi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mundi/terms/mundi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mundi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mundi/privacy/mundi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mundi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mundi/eligibility/mundi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mundi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mundi/ai-preferences/mundi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mundi-ai-preferences.yml
created: '2026-07-17'
description: Mundi is a digital cross-border trade finance platform for exporters, primarily connecting Mexican exporters with US importers. It provides non-recourse international factoring (invoice advances up to $10M USD / $200M MXN with rates from 0.9% per month), foreign-exchange spot and hedging across 100+ currencies, purchase-order and revolving-line financing, multi-currency virtual US accounts and international payments/collections, and digital cargo insurance. Backed by Speedinvest and Union Square Ventures, Mundi operates a customer web application but publishes no public developer API, SDK, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mundi.png
layout: provider
modified: '2026-10-06'
name: Mundi
nav: Providers
network: true
overview: 'Mundi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Trade Finance, Fintech, and Factoring.


  Mundi''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mundi/mundi-2026-08-07T184438.png
security:
- kind: domain-security
  name: Mundi Domain Security
  slug: mundi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mundi
tags:
- Company
- Financial Services
- Trade Finance
- Fintech
- Factoring
- Payments
- Foreign Exchange
- Cargo Insurance
- Cross-Border Trade
- Mexico
website: https://mundi.io/
---
