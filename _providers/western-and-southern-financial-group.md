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
artifact_total: 15
common:
- group: company
  title: ''
  type: Blog
  url: https://www.westernsouthern.com/about/newsroom
- group: auth
  href: https://artifacts.apis.io/western-and-southern-financial-group/security/western-and-southern-financial-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/western-and-southern-financial-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westernsouthern.com/
- group: start
  title: Customer Account Login
  type: Portal
  url: https://www.westernsouthern.com/wslife/log-in
- group: start
  title: Financial Professionals Portal
  type: Portal
  url: https://www.westernsouthern.com/financial-professionals
- group: start
  title: Distributor Annuity Products Portal
  type: Portal
  url: https://www.westernsouthern.com/distributors/products/annuities
- group: docs
  title: ''
  type: Documentation
  url: https://www.westernsouthern.com/
created: '2026-03-24'
description: Western & Southern Financial Group is a Fortune 500 diversified family of financial services companies headquartered in Cincinnati, Ohio. Founded in 1888, the group offers life insurance, annuities, mutual funds, asset management, retirement planning, and investment management through a family of subsidiaries including Western & Southern Life, Columbus Life, Gerber Life, Integrity Life, Lafayette Life, Fort Washington Investment Advisors, Touchstone Investments, and W&S Financial Group Distributors, with over $112 billion in assets under management.
features:
- description: Comprehensive life insurance portfolio including whole life, universal life, term life, key person, critical illness, and buy-sell agreement coverage across multiple subsidiaries.
  name: Life Insurance Products
- description: Fixed, indexed, variable, immediate, and deferred annuities for retirement accumulation and income through Integrity Life, Lafayette Life, and W&S Financial Group Distributors.
  name: Annuity Products
- description: Institutional and high-net-worth investment management through Fort Washington Investment Advisors, and mutual fund offerings through Touchstone Investments.
  name: Investment Management
- description: Columbus Life operates a fully digital platform for faster submission-to-commission processing for independent financial service representatives.
  name: Digital Insurance Platform
- description: Fabric by Gerber Life provides affordable term life insurance, will creation, and family financial organization via mobile app and digital platform.
  name: Direct-to-Consumer Digital Channel
- description: W&S Financial Group Distributors serves as a wholesale distributor of annuities and life insurance to financial institutions, banks, and independent advisors.
  name: Wholesale Distribution
- description: Online calculators for life insurance needs, retirement income, college savings, 401(k) projections, and withdrawal strategy planning.
  name: Retirement Planning Tools
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/western-and-southern-financial-group.png
integrations:
- description: Integration with DTCC's insurance and retirement services platform for producer authorization, annuity processing, and lifecycle management using ACORD standards.
  name: DTCC Insurance & Retirement Services
- description: Life and annuity data standards compliance using ACORD Next-Generation Digital Standards (NGDS) including JSON and YAML-based exchange formats for insurance transactions.
  name: ACORD Standards
- description: Product distribution partnership with Fidelity for annuity and insurance product offerings through Fidelity's advisor platform.
  name: Fidelity Institutional
layout: provider
modified: '2026-10-06'
name: Western & Southern Financial Group
nav: Providers
network: true
overview: 'Western & Southern Financial Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Financial Services, Annuities, Life Insurance, and Retirement.


  Western & Southern Financial Group''s developer surface includes engineering blog, developer portal, documentation, and 4 more developer resources.'
press:
- date: ''
  title: 'Training MVP Awards Best Practice: Western & Southern ...'
  url: https://trainingmag.com/training-mvp-awards-best-practice-western-southern-financial-groups-generative-artificial-intelligence-training-program/
- date: ''
  title: 2024 Annual Report
  url: https://www.westernsouthern.com/-/media/files/wsfg/2024-annual-report.pdf
- date: ''
  title: Western & Southern Financial Group Acquires Till ...
  url: https://www.prnewswire.com/news-releases/western--southern-financial-group-acquires-till-financial-expanding-into-digital-family-banking-services-and-investing-in-the-next-generation-302754657.html
- date: ''
  title: Western & Southern Financial Group
  url: https://www.reinsurancene.ws/tag/western-southern-financial-group/
- date: ''
  title: Western & Southern Financial Adds Group Term Life ...
  url: https://iireporter.com/western-southern-financial-adds-group-term-life-product-to-thumbscore/
random_paper: 1
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/western-and-southern-financial-group/western-and-southern-financial-group-2026-06-20T201402.png
security:
- kind: domain-security
  name: Western & Southern Financial Group Domain Security
  slug: western-and-southern-financial-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: western-and-southern-financial-group
tags:
- Insurance
- Financial Services
- Annuities
- Life Insurance
- Retirement
- Investment Management
- Fortune 500
use_cases:
- description: Independent agents and financial service representatives access product information, submit applications, and manage policies through the financial professionals portal.
  name: Agent/Producer Integration
- description: Banks, broker-dealers, and financial institutions distribute W&S annuity and life insurance products through wholesale partnership agreements.
  name: Institutional Distribution
- description: Advisors and clients use online tools and product solutions to build retirement income strategies using annuities and managed accounts.
  name: Retirement Income Planning
- description: Consumers purchase and manage term life insurance and estate planning documents digitally through the Fabric by Gerber Life mobile platform.
  name: Digital Life Insurance
website: https://www.westernsouthern.com/
---
