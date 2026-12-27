---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Trint Agentic Access
  operation_count: 20
  slug: trint-agentic-access
  summary_line: 20 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://upload.trint.com
  baseurl_source: declared
  description: Export transcripts and captions in various formats.
  name: Trint Export API
  slug: trint-export-api
- baseURL: https://upload.trint.com
  baseurl_source: declared
  description: Live/realtime transcription via an RTMP media stream.
  name: Trint Realtime API
  slug: trint-realtime-api
- baseURL: https://upload.trint.com
  baseurl_source: declared
  description: List and retrieve transcripts (files), folders, and shared drives.
  name: Trint Transcripts and Files API
  slug: trint-transcripts-and-files-api
- baseURL: https://upload.trint.com
  baseurl_source: declared
  description: Translate transcripts into other languages.
  name: Trint Translations API
  slug: trint-translations-api
- baseURL: https://upload.trint.com
  baseurl_source: declared
  description: Upload or ingest media and start automatic transcription.
  name: Trint Upload and Transcribe API
  slug: trint-upload-and-transcribe-api
- baseURL: https://upload.trint.com
  baseurl_source: declared
  description: Register callbacks for transcription lifecycle events.
  name: Trint Webhooks API
  slug: trint-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Trint Export API
  slug: open-trint-export-api
- collection_type: open
  name: Trint Export Realtime API
  slug: open-trint-realtime-api
- collection_type: open
  name: Trint Export Transcripts and Files API
  slug: open-trint-transcripts-and-files-api
- collection_type: open
  name: Trint Export Translations API
  slug: open-trint-translations-api
- collection_type: open
  name: Trint Export Upload and Transcribe API
  slug: open-trint-upload-and-transcribe-api
- collection_type: open
  name: Trint Export Webhooks API
  slug: open-trint-webhooks-api
- collection_type: open
  name: Trint API
  slug: open-trint
common:
- group: auth
  href: https://artifacts.apis.io/trint/security/trint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trint-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://app.trint.com/plans
- group: other
  href: https://artifacts.apis.io/trint/capabilities/trint-capability-edges.yml
  title: Trint Business Capability Map
  type: CapabilityMap
  url: capabilities/trint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trint/agentic-access/trint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trint/authentication/trint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trint-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trint
- group: company
  title: ''
  type: Website
  url: https://trint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.trint.com
- group: commercial
  href: https://artifacts.apis.io/trint/plans/trint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trint/rate-limits/trint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trint/finops/trint-finops.yml
  title: ''
  type: FinOps
  url: finops/trint-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://trint.com/blog
created: '2026-07-11'
description: Trint is an AI-powered audio and video transcription platform built for media, journalism, and enterprise content teams. It transcribes speech to text in dozens of languages, offers a collaborative editor, translation, and story-building tools, and exposes a documented REST API at dev.trint.com for uploading and transcribing media, listing and exporting transcripts (JSON, text, CSV, Word, SRT captions, EDL, Premiere XML), translating, running realtime transcription over an RTMP stream, and receiving webhook events.
finops:
- has_sources: true
  method: generated
  name: Trint Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: trint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trint.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trint.com over HTTP.
  name: Trint MCP Server
  slug: trint
modified: '2026-07-11'
name: Trint
nav: Providers
network: true
overview: 'Trint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Export API, Realtime API, Transcripts and Files API, and 3 more. Tagged areas include Audio Transcription, Transcription, Speech-to-Text, Media, and Journalism.


  The Trint catalog on APIs.io includes 1 Spectral governance ruleset.


  Trint''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Trint Plans Pricing
  plan_count: 5
  slug: trint-plans-pricing
- name: Trint Price Estimates
  plan_count: 0
  slug: trint-price-estimates
random_paper: 1
rate_limits:
- limit_count: 4
  name: Trint Rate Limits
  slug: trint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Trint API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 5
  slug: trint-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 31.4
    discoverability: 68.3
    operational_transparency: 7.1
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trint/trint-2026-09-02T164239.png
security:
- kind: authentication
  name: Trint Authentication
  slug: trint-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Trint Domain Security
  slug: trint-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trint
tags:
- Audio Transcription
- Transcription
- Speech-to-Text
- Media
- Journalism
- Artificial Intelligence
- Captions
website: https://trint.com/
---
