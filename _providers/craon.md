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
- group: auth
  href: https://artifacts.apis.io/craon/security/craon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/craon/llms/craon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craon-llms.txt
- group: company
  title: ''
  type: Website
  url: https://craon.ai
- group: start
  title: ''
  type: SignUp
  url: https://craon.ai/signup
created: '2026-07-17'
description: Craon (craon.ai) is an AI-native video editing platform where users edit through natural-language chat instead of a traditional timeline. Creators describe their intent in plain language — "make this more cinematic", "build tension before the reveal", "warm golden-hour grade" — and Craon's AI performs the cuts, color grading, pacing, silence removal, scene detection, subtitle generation, and emotional storytelling automatically. It targets content creators, YouTubers, social and short-form creators, filmmakers, and marketing teams who want professional results without timeline experience or color-theory skills, positioning itself as an AI-native alternative to CapCut, Adobe Premiere Pro, DaVinci Resolve, iMovie, Filmora, Runway, and Descript. Craon is an early-stage company surfaced as a portfolio company of 500 Global and added to the API Evangelist network. The product is a consumer web application with no public developer API; its only machine-facing surface today is a published
  /llms.txt for AI discovery.
image: https://craon.ai/opengraph-image
layout: provider
modified: '2026-07-18'
name: Craon
nav: Providers
network: true
overview: 'Craon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Editing, Artificial Intelligence, Video, and Content Creation.


  Craon''s developer surface includes signup flow and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/craon/craon-2026-07-25T210643.png
security:
- kind: domain-security
  name: Craon Domain Security
  slug: craon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: craon
tags:
- Company
- Video Editing
- Artificial Intelligence
- Video
- Content Creation
- Media
- Creative Tools
website: https://craon.ai
---
