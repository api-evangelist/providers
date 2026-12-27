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
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Otter.ai REST API enables Enterprise customers to programmatically upload audio and video files for transcription, retrieve speaker-identified transcripts, receive webhook notifications when speec
  name: Otter.ai API
  slug: otter-ai-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/otter-ai/security/otter-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/otter-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/otter-ai/security/otter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otter.ai
- group: docs
  title: ''
  type: Documentation
  url: https://otter.ai/api/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/otter-framework
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/otter-ai
- group: company
  title: ''
  type: Blog
  url: https://otter.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://otter.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.otter.ai/
- group: other
  title: ''
  type: X
  url: https://x.com/otter_ai
- group: commercial
  href: https://artifacts.apis.io/otter-ai/plans/otter-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otter-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/otter-ai/rate-limits/otter-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/otter-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/otter-ai/finops/otter-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/otter-ai-finops.yml
- group: company
  title: ''
  type: BlogPosts
  url: https://raw.githubusercontent.com/api-evangelist/otter-ai/refs/heads/main/blogs/blogs.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/otter-ai/refs/heads/main/json-ld/otter-ai-context.jsonld
created: '2026-06-13'
description: Otter.ai is an AI-powered meeting transcription and conversational intelligence platform that automatically records, transcribes, and summarizes meetings across Zoom, Google Meet, Microsoft Teams, and other video conferencing services. The platform provides a REST API for Enterprise customers to programmatically retrieve speech-to-text transcripts, speaker-identified conversation segments, and AI-generated meeting summaries. Developers can upload audio files, retrieve processed transcripts via webhooks, and integrate meeting intelligence into their own applications using bearer token authentication. Otter.ai also offers an MCP Server integration enabling AI assistants like Claude and ChatGPT to query meeting knowledge directly.
finops:
- has_sources: false
  method: generated
  name: Otter.ai Finops
  primary_unit: ''
  service_category: ''
  slug: otter-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/otter-ai.png
jsonld:
- class_count: 14
  name: Otter Ai Context
  property_count: 0
  slug: otter-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.otter.ai over HTTP.
  name: Otter.ai MCP Server
  slug: otter-ai
modified: '2026-06-13'
name: Otter.ai
nav: Providers
network: true
overview: 'Otter.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Transcription, Meeting Notes, Speech-to-Text, and Speaker Identification.


  The Otter.ai catalog on APIs.io includes 1 JSON-LD context.


  Otter.ai''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Otter.ai Plans Pricing
  plan_count: 4
  slug: otter-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 9
  name: Otter.ai Rate Limits
  slug: otter-ai-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 16.6
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/otter-ai/otter-ai-2026-06-20T191223.png
security:
- kind: domain-security
  name: Otter.ai Domain Security
  slug: otter-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Otter.ai Trust Center
  slug: otter-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: otter-ai
tags:
- Artificial Intelligence
- Transcription
- Meeting Notes
- Speech-to-Text
- Speaker Identification
- Meeting Intelligence
- Summary
website: https://otter.ai
---
