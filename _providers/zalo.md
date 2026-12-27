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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Send and manage messages, followers and content for a Zalo Official Account.
  name: Zalo Official Account API
  slug: official-account-api
- description: Send template-based transactional notification messages to Zalo users by phone number.
  name: Zalo Notification Service (ZNS) API
  slug: zns-api
- description: User login and profile access via OAuth v4 user access tokens.
  name: Zalo Social API
  slug: social-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/zalo/hosts/zalo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zalo-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://zalo.me/vi/blog
- group: auth
  href: https://artifacts.apis.io/zalo/security/zalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zalo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zalo.me
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zalo.me/docs
- group: start
  title: ''
  type: Portal
  url: https://developers.zalo.me/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.zalo.me/docs/social-api/tham-khao/user-access-token-v4
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://zalo.me
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Zalo is a Vietnamese messaging platform (VNG Corporation). Zalo For Developers documents the Official Account API, the Zalo Notification Service (ZNS) API for template-based transactional messages, the Social API with OAuth v4 user access tokens, and Zalo Mini App.
image: https://h5.zdn.vn/static/zalo-site/thumb.jpg
layout: provider
modified: '2026-10-13'
name: Zalo
nav: Providers
network: true
overview: 'Zalo is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, CPaaS, Vietnam, and Notification.


  Zalo''s developer surface includes engineering blog, documentation, developer portal, authentication, and 3 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zalo/zalo-2026-11-03T150410.png
security:
- kind: domain-security
  name: Zalo Domain Security
  slug: zalo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zalo
tags:
- Company
- Messaging
- CPaaS
- Vietnam
- Notification
website: https://zalo.me
---
