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
  type: BlogRSS
  url: https://www.blog.imajin.id/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://imajin.id
- group: company
  title: ''
  type: About
  url: https://imajin.id/about
- group: company
  title: ''
  type: Blog
  url: https://www.blog.imajin.id/
- group: operate
  title: ''
  type: Support
  url: https://imajin.id/help-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://imajin.id/help-center/faq
- group: start
  title: ''
  type: SignUp
  url: https://imajin.id/register
- group: start
  title: ''
  type: Login
  url: https://imajin.id/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imajin.id/terms-and-condition
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imajinmanufacture/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@imajinmanufacturing
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/imajin.id/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/imajin.id/
- group: auth
  href: https://artifacts.apis.io/imajin/security/imajin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imajin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/imajin/terms/imajin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imajin-terms-of-service.yml
created: '2026-07-17'
description: 'Imajin is an Indonesian online manufacturing marketplace (the "Indonesia Manufacturing Hub") that connects buyers with vetted manufacturers and machine shops through a project-based workflow: post a project, receive quotes, and track production through to delivery. It brokers rapid 3D printing and prototyping, high-precision mold and die making, SPM and custom part fabrication, mass production (stamping, plastics, and fabrication), CNC milling and turning at machining centers, and broader manufacturing projects. The platform offers an instant-quote tool, real-time project notifications, integrated company profiles, team and project management, and up-front payment handling for suppliers. Imajin is backed by 500 Global.'
image: https://imajinapp.s3.ap-southeast-1.amazonaws.com/v2/assets/images/Meta+Img.png
layout: provider
modified: '2026-10-06'
name: Imajin
nav: Providers
network: true
overview: 'Imajin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Marketplace, 3D Printing, and Prototyping.


  Imajin''s developer surface includes engineering blog, support, signup flow, YouTube channel, and 11 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imajin/imajin-2026-07-25T222122.png
security:
- kind: domain-security
  name: Imajin Domain Security
  slug: imajin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imajin
tags:
- Company
- Manufacturing
- Marketplace
- 3D Printing
- Prototyping
- CNC Machining
- Mold and Die
- Mass Production
- Fabrication
- Indonesia
- B2B
website: https://imajin.id
---
