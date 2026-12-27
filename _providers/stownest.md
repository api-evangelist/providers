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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/stownest/hosts/stownest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stownest-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stownest/security/stownest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stownest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stownest.com
- group: company
  title: ''
  type: Blog
  url: https://stownest.com/blog/
- group: start
  title: ''
  type: Login
  url: https://storage.stownest.com/
- group: operate
  title: ''
  type: Support
  url: https://stownest.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://stownest.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stownest.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stownest.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stownest.com/privacy
coverage:
  checked: '2026-12-23'
  detail: StowNest sells physical valet storage and moving services in India; its site, FAQ and customer dashboard (storage.stownest.com, a login-only React app) expose no documented API, SDK, spec or developer portal, and /api, /developers and /docs all 404.
  evidence:
  - status: 200
    url: https://stownest.com
  - status: 404
    url: https://stownest.com/api
  - status: 404
    url: https://stownest.com/developers
  - status: 404
    url: https://stownest.com/docs
  - status: 200
    url: https://storage.stownest.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: StowNest (Stownest Technologies Pvt Ltd) is a valet self-storage and packers-and-movers company operating across major Indian cities since 2019. It offers household storage, business storage and home or office relocation with doorstep pickup and delivery, barcode tracking of every stored item, 24/7 CCTV monitoring and insurance on stored goods. Customers book through an online quote form and manage pickups and returns in a web dashboard; the company publishes no public API, SDK or developer program.
image: https://stownest.com/img/content/bgs/V2/background-1.webp
layout: provider
modified: '2026-12-23'
name: StowNest
nav: Providers
network: true
overview: 'StowNest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Self Storage, Moving, Logistics, and Warehousing.


  StowNest''s developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: StowNest Plans Pricing
  plan_count: 0
  slug: stownest-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StowNest Domain Security
  slug: stownest-domain-security
  summary_line: TLSv1.2
slug: stownest
tags:
- Company
- Self Storage
- Moving
- Logistics
- Warehousing
- India
website: https://stownest.com
---
