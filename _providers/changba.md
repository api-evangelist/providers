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
api_count: 1
apis:
- description: Chinese mobile karaoke platform API (no public spec discovered)
  name: Changba API
  slug: changba-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/changba/hosts/changba-hosts.yml
  title: ''
  type: Hosts
  url: hosts/changba-hosts.yml
- group: operate
  title: ''
  type: Support
  url: http://changba.com/now/help/helpcenter.php?typeid=1
- group: auth
  href: https://artifacts.apis.io/changba/security/changba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://changba.com
coverage:
  checked: '2026-10-08'
  detail: The main site returns a JavaScript shell and no machine‑readable API documentation was found.
  evidence:
  - status: 200
    url: https://changba.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: Changba (唱吧) is a Chinese mobile karaoke platform offering a large community for singing, sharing performances, and discovering music. The service provides a mobile app across iOS, Android, and Windows Phone, featuring millions of high‑quality backing tracks, user‑generated recordings, live streaming, and social interaction. It operates under Beijing CoolTech Technology Co., Ltd., with a focus on music entertainment and user‑generated content, and maintains a comprehensive website changba.com that showcases its features, licensing, and corporate information.
layout: provider
modified: '2026-10-08'
name: Changba
nav: Providers
network: true
overview: 'Changba is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Karaoke, Mobile App, Community, and Entertainment.


  Changba''s developer surface includes support and 3 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/changba/changba-2026-11-03T123822.png
security:
- kind: domain-security
  name: Changba Domain Security
  slug: changba-domain-security
  summary_line: TLSv1.3
slug: changba
tags:
- Music
- Karaoke
- Mobile App
- Community
- Entertainment
website: https://changba.com
---
