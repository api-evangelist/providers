---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API for integrating apps with Big Cartel e‑commerce platform
  name: Big Cartel API
  slug: big-cartel-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/big-cartel/plans/big-cartel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/big-cartel-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/big-cartel/well-known/big-cartel-changelog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/big-cartel-changelog-security.txt
- group: agent
  href: https://artifacts.apis.io/big-cartel/well-known/big-cartel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/big-cartel-well-known.yml
- group: other
  href: https://artifacts.apis.io/big-cartel/hosts/big-cartel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/big-cartel-hosts.yml
- group: other
  href: https://artifacts.apis.io/big-cartel/vendors/big-cartel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/big-cartel-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bigcartel.com/
- group: auth
  title: ''
  type: Security
  url: https://www.bigcartel.com/resources/help/topic/security
- group: start
  title: ''
  type: Login
  url: https://my.bigcartel.com/login
- group: start
  href: https://developers.bigcartel.com/
  title: ''
  type: DeveloperPortal
  url: https://developers.bigcartel.com/?_gl=1*wdcf25*_gcl_au*MTUxOTgyMTI3OS4xNzM2NTA3MDU2*_ga*MTE2NzQzNTcyMy4xNzM2NTA3MDU2*_ga_QZ4HDFTSEZ*MTc0MTk2OTIyOC4yNy4wLjE3NDE5NjkyMjguNjAuMC4yMDc2Mzg5OTg4
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bigcartel
- group: auth
  href: https://artifacts.apis.io/big-cartel/security/big-cartel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/big-cartel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigcartel.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bigcartel.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bigcartel.com/api/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bigcartel.com/product/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bigcartel.com/product/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.bigcartel.com
- group: company
  title: ''
  type: Blog
  url: https://www.bigcartel.com/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigcartel.com/resources/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigcartel.com/resources/policies/privacy-policy
coverage:
  checked: '2026-11-29'
  detail: Developers site returns a JavaScript challenge and renders content only in a browser, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.bigcartel.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Big Cartel provides an e‑commerce platform that enables independent creators, artists, and small businesses to set up online stores quickly and affordably. The service offers customizable templates, product management, payment processing, and marketing tools, allowing sellers to focus on their craft while the platform handles the technical and transactional aspects. With a free tier and paid plans, Big Cartel supports a range of needs from hobbyists to growing brands, emphasizing simplicity, low cost, and community support.
image: https://images.prismic.io/bigcartel-staging/aC5zuCdWJ-7kSawy_opengraph.png?auto=format,compress&rect=0,0,1200,630&w=2400&h=1260
layout: provider
modified: '2026-11-29'
name: Big Cartel
nav: Providers
network: true
overview: 'Big Cartel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Creators, Small Business, Online Store, and Platform.


  Big Cartel''s developer surface includes documentation, API reference, getting-started guide, pricing, support, engineering blog, and 14 more developer resources.'
plans:
- name: Big Cartel Plans Pricing
  plan_count: 2
  slug: big-cartel-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.5
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Big Cartel Domain Security
  slug: big-cartel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: big-cartel
tags:
- E-Commerce
- Creators
- Small Business
- Online Store
- Platform
website: https://www.bigcartel.com
---
