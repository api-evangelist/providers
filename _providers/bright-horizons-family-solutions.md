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
- group: auth
  href: https://artifacts.apis.io/bright-horizons-family-solutions/security/bright-horizons-family-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-horizons-family-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brighthorizons.com
- group: company
  title: ''
  type: About
  url: https://www.brighthorizons.com/about-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.brighthorizons.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.brighthorizons.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://careers.brighthorizons.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bright-horizons-family-solutions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brighthorizons
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Bright_Horizons
- group: company
  title: ''
  type: Blog
  url: https://www.brighthorizons.com/newsroom
created: '2026-05-05'
description: 'Bright Horizons Family Solutions Inc. (NYSE: BFAM) is the largest provider of employer-sponsored child care in the United States, headquartered in Newton, Massachusetts and founded in 1986 by Linda Mason and Roger Brown. The company operates more than 1,000 early-education and child-care centers across the US, UK, Netherlands, and India, serving roughly 1,450 employer clients through three core lines: Full Service Center-Based Child Care (on-site and near-site centers for employer-sponsored families), Back-Up Care (last-minute child, adult/elder, and pet care via in-home and in-center networks), and Educational Advisory Services. The Educational Advisory segment is anchored by EdAssist by Bright Horizons (tuition assistance, student loan repayment, and workforce education administration covering 257 employer clients, 4.7 million eligible learners, and more than $1 billion in education and loan payments administered annually), College Coach (college admissions coaching delivered
  as an employee benefit), and Sittercity (consumer caregiver marketplace acquired in 2020 and offered through corporate benefits). Bright Horizons sells exclusively to enterprise HR and benefits buyers — 72 of the Fortune 1000''s top 100 companies use EdAssist — and does not publish public APIs, SDKs, a developer portal, status page, or a public GitHub organization. The brighthorizons GitHub org exists but contains zero public repositories. This profile documents the corporate structure, segment portfolio, and employer-benefit positioning of a child-care and family-benefits operator that runs a closed B2B technology stack with no third-party developer surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bright-horizons-family-solutions.png
layout: provider
modified: '2026-05-23'
name: Bright Horizons Family Solutions
nav: Providers
network: true
overview: 'Bright Horizons Family Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Childcare, Early Childhood Education, Employee Benefits, Back-Up Care, and Tuition Assistance.


  Bright Horizons Family Solutions'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.82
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bright-horizons-family-solutions/bright-horizons-family-solutions-2026-06-20T173702.png
security:
- kind: domain-security
  name: Bright Horizons Family Solutions Domain Security
  slug: bright-horizons-family-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bright-horizons-family-solutions
tags:
- Childcare
- Early Childhood Education
- Employee Benefits
- Back-Up Care
- Tuition Assistance
- Education Benefits
- Workforce Education
- Family Care
- Caregiver Marketplace
- Fortune 1000
website: https://www.brighthorizons.com
---
