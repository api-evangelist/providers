---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
- group: company
  title: ''
  type: Website
  url: https://www.supponor.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supponor.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://supponor.com/get-in-touch/
- group: company
  title: ''
  type: Blog
  url: https://supponor.com/insight/
- group: auth
  href: https://artifacts.apis.io/supponor/security/supponor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supponor-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supponor
- group: agent
  href: https://artifacts.apis.io/supponor/llms/supponor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supponor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/supponor/plans/supponor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supponor-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/supponor/privacy/supponor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supponor-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Supponor sells AIR, HUB and Data Room as a managed enterprise service to leagues and broadcasters and publishes no developer program at all — api/developer/docs/developers .supponor.com do not resolve, the eight-page WordPress site has no developer, pricing or terms page, and the only machine surface that exists is the Supponor Hub SPA's own private AWS AppSync GraphQL backend, which returns 401 UnauthorizedException to anonymous introspection and is application plumbing rather than a published API.
  evidence:
  - status: 0
    url: https://api.supponor.com/
  - status: 0
    url: https://developer.supponor.com/
  - status: 404
    url: https://supponor.com/openapi.json
  - status: 404
    url: https://supponor.com/llms.txt
  - status: 404
    url: https://supponor.com/.well-known/agent-card.json
  - status: 404
    url: https://hub.supponor.com/.well-known/agent-card.json
  - status: 401
    url: https://otxjbsi6mnb4fd5dpijwg776fy.appsync-api.eu-central-1.amazonaws.com/graphql
  - status: 200
    url: https://supponor.com/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Supponor is a virtual advertising technology company for live sports broadcasting, now part of TGI Sport. Its software digitally replaces and inserts in-venue brand placements with real-time overlays, letting broadcasters serve region-targeted advertising across multiple feeds, languages, surfaces, and camera angles. Core products include AIR, an AI-driven virtual advertising platform for live broadcast; HUB, a pre-event suite for fixtures, inventory, playlists, creative and approvals; and Data Room, a post-event analytics platform for reporting, video storage, and performance metrics. Supponor works across any sport and surface with remotely deployable, all-weather technology, and is used by organizations including FC Bayern, the NHL, The FA, Serie A, and La Liga. Added to the API Evangelist network as a portfolio company of Northzone; it publishes a corporate and careers web presence but no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supponor.png
layout: provider
modified: '2026-08-12'
name: Supponor
nav: Providers
network: true
overview: 'Supponor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Advertising, AdTech, and Sports.


  Supponor''s developer surface includes support, engineering blog, and 7 more developer resources.'
plans:
- name: Supponor Plans Pricing
  plan_count: 0
  slug: supponor-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.6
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
screenshot: https://apis.io/screenshots/supponor/supponor-2026-09-02T161310.png
security:
- kind: domain-security
  name: Supponor Domain Security
  slug: supponor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: supponor
tags:
- Company
- Enterprise
- Advertising
- AdTech
- Sports
- Broadcasting
- Media
- Virtual Advertising
- Video
website: https://www.supponor.com
---
