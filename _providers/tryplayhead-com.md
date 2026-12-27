---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/tryplayhead-com/security/tryplayhead-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryplayhead-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryplayhead.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tryplayhead.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tryplayhead.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tryplayhead.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryplayhead.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryplayhead.com/terms
- group: company
  title: ''
  type: Blog
  url: https://tryplayhead.com/blog
created: '2026-11-27'
description: Playhead provides competitor ad analysis for video ads, extracting hooks, beats, claims, offers and pacing frame‑by‑frame from ads on Meta, TikTok, Instagram and YouTube. It runs in the browser, in AI assistants, and via an API, allowing users to search up to ten ads at a time without needing an ad account. The service helps marketers understand why ads work and craft better creatives.
json_schemas:
- name: AskRequest
  property_count: 11
  slug: tryplayhead-com-ask-request
- name: AskResult
  property_count: 11
  slug: tryplayhead-com-ask-result
- name: AttachStreamRequest
  property_count: 6
  slug: tryplayhead-com-attach-stream-request
- name: CreditsResult
  property_count: 9
  slug: tryplayhead-com-credits-result
- name: Stream
  property_count: 16
  slug: tryplayhead-com-stream
- name: TranscriptRequest
  property_count: 10
  slug: tryplayhead-com-transcript-request
jsonld:
- class_count: 18
  name: Tryplayhead Com Context
  property_count: 108
  slug: tryplayhead-com-context
layout: provider
modified: '2026-11-27'
name: Playhead
nav: Providers
network: true
overview: 'Playhead publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Video, Competitor Analysis, and Artificial Intelligence.


  The Playhead catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Playhead''s developer surface includes documentation, pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Playhead Plans Pricing
  plan_count: 5
  slug: tryplayhead-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Playhead API Rules
  rule_count: 69
  severity_counts:
    error: 61
    hint: 0
    info: 4
    warn: 4
  slug: tryplayhead-com-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.93
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.5
    catalog_earned_first_party: 12.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 17.5
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Playhead Domain Security
  slug: tryplayhead-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryplayhead-com
tags:
- Advertising
- Marketing
- Video
- Competitor Analysis
- Artificial Intelligence
website: https://tryplayhead.com/
---
