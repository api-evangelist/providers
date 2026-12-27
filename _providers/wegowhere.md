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
  url: https://www.wegowhere.com
- group: company
  title: ''
  type: Blog
  url: https://www.wegowhere.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://link.wegowhere.com/download
- group: operate
  title: ''
  type: Support
  url: mailto:ty@wegowhere.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wegowhere.notion.site/tou
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wegowhere.notion.site/pp
- group: auth
  href: https://artifacts.apis.io/wegowhere/security/wegowhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wegowhere-domain-security.yml
created: '2026-07-17'
description: WeGoWhere is a consumer social-activity coordination mobile app (originally launched as EatMatch) that helps friends discover what the people around them are doing and join those plans in real life. Available on iOS and Android with more than 700,000 active users, the app centers each hangout on a dedicated group chat for attendees plus high-resolution photo and video sharing, spanning activities such as dining, movies, photography, sports, karaoke, and general socializing. Based in Bangkok, Thailand, the company raised US$1.2M in seed funding in 2023 and is backed by 500 Global. WeGoWhere is a consumer mobile product and does not currently publish a public API, developer platform, or SDK.
image: https://cdn.prod.website-files.com/645e91988df36ff0db32b193/6460e95fb2d9344aaa85e33c_icon-30.png
layout: provider
modified: '2026-07-21'
name: WeGoWhere
nav: Providers
network: true
overview: 'WeGoWhere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Mobile App, Social Network, and Activity Planning.


  WeGoWhere''s developer surface includes engineering blog, signup flow, support, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 5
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
    - thailand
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wegowhere/wegowhere-2026-09-02T170552.png
security:
- kind: domain-security
  name: WeGoWhere Domain Security
  slug: wegowhere-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: wegowhere
tags:
- Company
- Social
- Mobile App
- Social Network
- Activity Planning
- Event
- Consumer
- Thailand
website: https://www.wegowhere.com
---
