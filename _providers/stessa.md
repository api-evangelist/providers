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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/stessa/security/stessa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stessa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stessa/security/stessa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stessa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stessa.com
- group: other
  title: ''
  type: WebApplication
  url: https://app.stessa.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stessa.com/pricing/
- group: other
  title: ''
  type: Features
  url: https://www.stessa.com/features/
- group: build
  title: ''
  type: RentCollection
  url: https://www.stessa.com/rent-collection/
- group: other
  title: ''
  type: TenantScreening
  url: https://www.stessa.com/tenant-screening/
- group: other
  title: ''
  type: Banking
  url: https://www.stessa.com/banking/
- group: other
  title: ''
  type: Leasing
  url: https://www.stessa.com/leasing/
- group: other
  title: ''
  type: Marketplace
  url: https://www.stessa.com/marketplace/
- group: company
  title: ''
  type: Blog
  url: https://www.stessa.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.stessa.com
- group: operate
  title: ''
  type: Community
  url: https://community.stessa.com
- group: other
  title: ''
  type: Parent
  url: https://www.roofstock.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/stessa
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/stessa_app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stessa
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/stessa
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/stessa
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/stessa-rental-property-tracker/id1252342941
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.stessa.stessa
- group: operate
  title: ''
  type: Contact
  url: https://www.stessa.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stessa.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stessa.com/privacy-policy/
created: '2026-05-25'
description: Stessa is a financial reporting, accounting, and management platform for rental property owners and small-to-mid-size landlords, headquartered in San Francisco and operated as a brand of Roofstock alongside Mynd and RentPrep. The platform helps owners track unlimited properties and portfolios with automated bank and credit card feeds, transaction categorization, mileage tracking, receipt scanning, Schedule E-ready tax reporting, online rent collection, tenant screening through RentPrep, e-signature leasing with 50+ legal templates, maintenance request tracking, and property-specific Stessa Cash Management accounts with high-yield APY and FDIC insurance up to $3M per entity. Stessa is delivered as a web app and iOS/Android mobile apps with three tiers — Essentials (free), Manage, and Pro — and serves more than 350,000 landlords. Bank, credit card, and payment data flows in through aggregator partners (Plaid-style open banking) rather than a public Stessa API, and the only developer-facing
  GitHub presence is an org with a handful of forked Ruby and Vue.js utilities. There is no public Stessa REST API, no developer portal, no SDKs, and no published webhooks; the Stessa community has open feature requests for a public API to pull reports and transactions, but none has shipped.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stessa.png
layout: provider
modified: '2026-05-25'
name: Stessa
nav: Providers
network: true
overview: 'Stessa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Landlords, Rental Property, Property Management, and Accounting.


  Stessa''s developer surface includes pricing, engineering blog, GitHub presence, YouTube channel, and 21 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.4
      score: 11.7
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stessa/stessa-2026-06-20T194548.png
security:
- kind: domain-security
  name: Stessa Domain Security
  slug: stessa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stessa Vulnerability Disclosure
  slug: stessa-vulnerability-disclosure
  summary_line: no policy recorded
slug: stessa
tags:
- Real Estate
- Landlords
- Rental Property
- Property Management
- Accounting
- Bookkeeping
- Financial Reporting
- Tax Reporting
- Rent Collection
- Tenant Screening
- Banking
- Roofstock
website: https://www.stessa.com
---
