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
- group: other
  href: https://artifacts.apis.io/tving/hosts/tving-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tving-hosts.yml
- group: other
  href: https://artifacts.apis.io/tving/vendors/tving-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tving-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tving/security/tving-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tving-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tving.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tving.com/policy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tving.com/policy/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.tving.com/help/notice
- group: start
  title: ''
  type: Login
  url: https://www.tving.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://team.tving.com
coverage:
  checked: '2026-12-25'
  detail: TVING is a consumer Korean OTT streaming service with no public developer program; its homepage serves a Next.js consumer app (200 with browser UA, not bot-blocked), /robots.txt and /sitemap.xml describe only consumer content and AI-crawler policy, /developers and /api return the default 404 HTML shell, api.tving.com's root returns an S3 AccessDenied (no openapi.json/swagger.json), and no developer, developers, or docs subdomain resolves.
  evidence:
  - status: 200
    url: https://www.tving.com/
  - status: 404
    url: https://www.tving.com/developers
  - status: 404
    url: https://www.tving.com/api
  - status: 403
    url: https://api.tving.com/openapi.json
  - status: 403
    url: https://api.tving.com/swagger.json
  - status: 200
    url: https://www.tving.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TVING is a South Korean subscription streaming service operated by TVING Corp., a CJ-affiliated company headquartered in Seoul. The platform streams Korean and international dramas, movies, variety and entertainment shows, anime, news, live sports and short-form video, positioning itself as a leading K-culture OTT destination.
image: https://image.tving.com/public/img/tving-og.jpg
layout: provider
modified: '2026-12-25'
name: TVING
nav: Providers
network: true
overview: 'TVING is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, OTT, Video, Entertainment, and Media.


  TVING''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TVING Domain Security
  slug: tving-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tving
tags:
- Streaming
- OTT
- Video
- Entertainment
- Media
- South Korea
- Television
website: https://www.tving.com
---
