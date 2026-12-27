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
  href: https://artifacts.apis.io/barclays-us/security/barclays-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barclays-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cards.barclaycardus.com/
- group: company
  title: ''
  type: About
  url: https://cards.barclaycardus.com/banking/about-us/
- group: company
  title: ''
  type: Blog
  url: https://cards.barclaycardus.com/banking/about-us/news-and-views/
- group: operate
  title: ''
  type: Support
  url: https://cards.barclaycardus.com/banking/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cards.barclaycardus.com/banking/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cards.barclaycardus.com/banking/terms-of-use/
- group: auth
  title: ''
  type: SecurityCenter
  url: https://www.barclaycardus.com/servicing/security-center
- group: other
  title: ''
  type: ParentCompany
  url: https://www.barclays.com/
- group: commercial
  href: https://artifacts.apis.io/barclays-us/terms/barclays-us-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barclays-us-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barclays-us/privacy/barclays-us-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barclays-us-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barclays-us/eligibility/barclays-us-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barclays-us-eligibility.yml
created: '2026-07-23'
description: Barclays US is the United States consumer banking arm of Barclays PLC, operated through Barclays Bank Delaware, a Delaware state-chartered bank headquartered in Wilmington. Doing business as Barclays US (barclaysus.com redirects to cards.barclaycardus.com), it is one of the largest co-branded credit card issuers in the country, running highly customized card programs for major travel, airline, retail, and affinity partners (JetBlue, American Airlines, Wyndham, AARP, Gap, and others), alongside small-business cards, installment loans, point-of-sale financing, and a direct-to-consumer online savings and CD franchise. Unlike Barclays UK — which operates a mandated PSD2 Open Banking API Exchange at developer.barclays.com — the US consumer entity publishes no first-party public developer portal or downloadable API specification. US open finance is voluntary and fragmented, so consumer- permissioned account and card data from Barclays US is reached in practice through third-party
  data aggregators rather than a documented first-party API. No FDX-conformant data-access endpoint or formally stated CFPB Section 1033 posture is published on the US site as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Barclays US
nav: Providers
network: true
overview: 'Barclays US is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Cards, and Consumer Banking.


  Barclays US''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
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
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barclays-us/barclays-us-2026-07-25T202401.png
security:
- kind: domain-security
  name: Barclays US Domain Security
  slug: barclays-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: barclays-us
tags:
- Financial Services
- Banking
- United States
- Credit Cards
- Consumer Banking
- Co-Brand Cards
- Open Finance
website: https://cards.barclaycardus.com/
---
