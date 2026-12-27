---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Strongly-typed GraphQL API to query and mutate the Rad TV platform — catalog (features, series, seasons, episodes, streams, miniseries), content management, uploads (TUS resumable), transcoding with A
  name: Rad TV GraphQL API
  slug: rad-tv-graphql-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://rad.live/blog/
- group: company
  title: ''
  type: Website
  url: https://rad.live/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rad.live/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rad.live/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rad.live/docs/graphql/types
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.rad.live/docs/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://developers.rad.live/docs/getting-started/quickstart
- group: agent
  href: https://artifacts.apis.io/rad/llms/rad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rad-llms.txt
- group: agent
  href: https://artifacts.apis.io/rad/well-known/rad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rad-well-known.yml
- group: start
  title: ''
  type: SignUp
  url: https://rad.live/signup
- group: start
  title: ''
  type: Login
  url: https://rad.live/login
- group: commercial
  title: ''
  type: Pricing
  url: https://rad.live/premium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.rad.live/terms
- group: agent
  href: https://artifacts.apis.io/rad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rad/security/rad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rad-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rad/terms/rad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rad/eligibility/rad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rad-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rad/ai-preferences/rad-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rad-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rad/data-license/rad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rad-data-license.yml
created: '2026-07-17'
description: Rad TV (Rad.) is a two-sided subscription video platform connecting content creators with consumers. For creators it offers AI-powered content enhancement tools — video upscaling to 4K/8K (Real-ESRGAN/ESPCN), stereo-to-surround audio upmixing, multilingual AI subtitling in 40+ languages, and viral thumbnail/title prediction with actionable recommendations — plus multi-platform monetization. For consumers it provides streaming plus private cloud storage with sideloading to PS5/PSVR2, DLNA/uPnP, RSS, and Plex/Jellyfin compatibility across web, iOS, Android, Android TV, Apple TV, and PlayStation. Developers build on the platform through a strongly-typed GraphQL API (api.rad.live/graphql), a Model Context Protocol (MCP) server exposing 34 agent tools, Bearer-token/API-key auth and OAuth 2.1 (PKCE), TUS resumable uploads, and a full published documentation site.
image: https://rad.live/rad-new-seo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.rad.live over HTTP; 34 tools listed.
  name: Rad. MCP Server
  slug: rad-tv
modified: '2026-10-06'
name: Rad.
nav: Providers
network: true
overview: 'Rad. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Streaming, Creator Economy, and Artificial Intelligence.


  Rad.''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, signup flow, pricing, and 12 more developer resources.'
random_paper: 31
scopes:
- name: Rad. Scopes
  scope_count: 1
  slug: rad-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 40.2
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 39.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rad/rad-2026-09-02T152743.png
security:
- kind: authentication
  name: Rad. Authentication
  slug: rad-authentication
  summary_line: http-bearer/apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Rad. Domain Security
  slug: rad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Predict content virality before publishing
  slug: rad-predict-virality
  url: https://artifacts.apis.io/rad/skills/rad-predict-virality.md
- name: Publish an AI-enhanced video to Rad TV
  slug: rad-publish-enhanced-video
  url: https://artifacts.apis.io/rad/skills/rad-publish-enhanced-video.md
- name: Cross-publish between Rad TV and YouTube
  slug: rad-youtube-cross-publish
  url: https://artifacts.apis.io/rad/skills/rad-youtube-cross-publish.md
slug: rad
tags:
- Company
- Video
- Streaming
- Creator Economy
- Artificial Intelligence
- Media
- Monetization
- GraphQL
- MCP
website: https://rad.live/
---
