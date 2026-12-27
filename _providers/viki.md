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
- group: company
  title: ''
  type: Blog
  url: https://www.viki.com/press
- group: other
  title: Rakuten
  type: ParentCompany
  url: https://apis.io/providers/rakuten/
- group: company
  title: ''
  type: Website
  url: https://viki.com
- group: operate
  title: ''
  type: Support
  url: https://support.viki.com
- group: auth
  href: https://artifacts.apis.io/viki/security/viki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viki-domain-security.yml
created: '2026-07-17'
description: Viki (Rakuten Viki) is a global video streaming service specializing in Korean dramas, Chinese dramas, and other Asian television shows and movies, subtitled into more than 200 languages by a community of volunteer contributors (the name is a portmanteau of "video" and "wiki"). Founded as a startup backed by 500 Global, Andreessen Horowitz (a16z), and CRV, Viki was acquired by Rakuten in 2013 and now operates as part of Rakuten's media portfolio. The consumer product streams licensed content on web, mobile, and connected-TV apps, funded by advertising and a Viki Pass subscription. Viki does not publish a public developer API or developer portal; it exposes an internal application API (api.viki.io) that powers its own clients and requires app credentials, and a community contribution platform for volunteer subtitlers and segmenters. This profile was surfaced as a venture-portfolio lead and enriched with the honest finding that there is no public API surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viki.png
layout: provider
modified: '2026-10-06'
name: Viki
nav: Providers
network: true
overview: 'Viki is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Video, Entertainment, and Media.


  Viki''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viki/viki-2026-09-02T165914.png
security:
- kind: domain-security
  name: Viki Domain Security
  slug: viki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viki
tags:
- Company
- Streaming
- Video
- Entertainment
- Media
- Korean Drama
- Subtitling
- Rakuten
website: https://viki.com
---
