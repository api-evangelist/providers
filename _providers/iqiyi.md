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
- description: RESTful API for the iQIYI SaaS / OTT platform, covering Video, Channel, Category, Album, Search, and Player resources, with an Authentication section and a getting-started tutorial. Used by partners b
  name: iQIYI SaaS OTT Developer API
  slug: iqiyi-saas-ott-developer-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://iqiyi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://saas.iqiyi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://saas.iqiyi.com/kszt/Developer_Documentation.html
- group: docs
  title: ''
  type: APIReference
  url: https://saas.iqiyi.com/kszt/api_reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://saas.iqiyi.com/kszt/getStarted.html
- group: operate
  title: ''
  type: Support
  url: mailto:SaaS_Service@qiyi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iqiyi
- group: auth
  href: https://artifacts.apis.io/iqiyi/security/iqiyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iqiyi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/iqiyi/llms/iqiyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iqiyi-llms.txt
created: '2026-07-17'
description: iQIYI is one of China's largest online video streaming and entertainment platforms, delivering movies, TV dramas, variety shows, animation, documentaries, and original content across web, mobile (Android/iOS), and OTT/smart-TV devices. Beyond its consumer service, iQIYI runs a SaaS / OTT developer platform that lets partners launch their own branded streaming service with a RESTful API covering Video, Channel, Album, Search, and Player resources, plus AVOD/SVOD/TVOD monetization, analytics, audience management, and DRM. iQIYI also operates the QIYU XR developer platform for VR/AR device applications and maintains an active open-source GitHub organization. This profile entered the API Evangelist network as a portfolio lead of Hongshan and has been enriched from iQIYI's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iqiyi.png
layout: provider
modified: '2026-07-19'
name: iQIYI
nav: Providers
network: true
overview: 'iQIYI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Video, Streaming, and Media.


  iQIYI''s developer surface includes documentation, API reference, getting-started guide, support, and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iqiyi/iqiyi-2026-07-25T222858.png
security:
- kind: domain-security
  name: iQIYI Domain Security
  slug: iqiyi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iqiyi
tags:
- Company
- Technology
- Video
- Streaming
- Media
- Entertainment
- OTT
- Software-as-a-Service
website: https://iqiyi.com
---
