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
  url: https://go-work.com
- group: commercial
  title: ''
  type: Pricing
  url: https://go-work.com/plans
- group: company
  title: ''
  type: Blog
  url: https://go-work.com/blog
- group: operate
  title: ''
  type: Support
  url: https://go-work.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://go-work.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://app.go-work.com/web/book/desk
- group: start
  title: ''
  type: Login
  url: https://app.go-work.com/web/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go-work.com/privacy-policy
- group: other
  title: ''
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.rework.app
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/gowork-app/id6742314590
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/letsgowork/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lets.gowork
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/letsgowork
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC5n7BUsGnzcR8RthcFnXoVw
- group: auth
  href: https://artifacts.apis.io/gowork/security/gowork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gowork-domain-security.yml
- group: other
  href: https://artifacts.apis.io/gowork/privacy/gowork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gowork-privacy-policy.yml
created: '2026-07-17'
description: GoWork is Indonesia's largest premium coworking and flexible office space provider, operating more than 25 locations across Jakarta, Tangerang, Surabaya, Bali, and Medan. Formed from the 2018 merger of GoWork and Rework, the company offers private offices, dedicated desks, coworking memberships, virtual offices, meeting and event spaces, plus podcast and live-streaming studios. It also bundles business services such as company incorporation, tax and accounting, visa and work-permit processing, and legal support. Members discover, book, and manage workspace through the GoWork mobile apps and web booking platform. GoWork is backed by 500 Global and is tracked in the API Evangelist network as a company profile.
image: https://go-work.com/assets/images/og-image.png
layout: provider
modified: '2026-07-19'
name: GoWork
nav: Providers
network: true
overview: 'GoWork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-Working, Office Space, Flexible Workspace, and Workspace.


  GoWork''s developer surface includes pricing, engineering blog, support, signup flow, YouTube channel, and 11 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 6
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
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gowork/gowork-2026-07-25T220148.png
security:
- kind: domain-security
  name: GoWork Domain Security
  slug: gowork-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gowork
tags:
- Company
- Co-Working
- Office Space
- Flexible Workspace
- Workspace
- Real Estate
- PropTech
- Indonesia
website: https://go-work.com
---
