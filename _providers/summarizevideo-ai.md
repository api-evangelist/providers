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
- description: Video summarization API providing endpoints to submit video URLs and retrieve concise summaries.
  name: SummarizeVideo API
  slug: summarizevideo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/summarizevideo-ai/plans/summarizevideo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/summarizevideo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/summarizevideo-ai/llms/summarizevideo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/summarizevideo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/summarizevideo-ai/hosts/summarizevideo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/summarizevideo-ai-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://summarizevideo.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://summarizevideo.ai/pricing
- group: auth
  href: https://artifacts.apis.io/summarizevideo-ai/security/summarizevideo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summarizevideo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://summarizevideo.ai/
coverage:
  checked: '2026-11-25'
  detail: Pricing page provides API description but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://summarizevideo.ai/pricing
  - status: 0
    url: https://api.summarizevideo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SummarizeVideo.ai provides an AI-powered video summarization service that transforms long-form video content into concise textual summaries and transcripts. Users can paste public video URLs (e.g., YouTube) and receive key points, making it easier to decide whether to watch the full video. The platform supports educational, research, and professional use cases, offering free daily limits and a one-time Founding Pass for extended usage. It is operated by Hwee‑Boon Yar and emphasizes privacy, with no subscription required for basic access.
image: https://summarizevideo.ai/og.png
layout: provider
modified: '2026-11-25'
name: SummarizeVideo.ai
nav: Providers
network: true
overview: 'SummarizeVideo.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Summarization, Productivity, Education, and Free Tier.


  SummarizeVideo.ai''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: SummarizeVideo.ai Plans Pricing
  plan_count: 2
  slug: summarizevideo-ai-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 18.4
      score: 3.4
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SummarizeVideo.ai Domain Security
  slug: summarizevideo-ai-domain-security
  summary_line: TLSv1.3
slug: summarizevideo-ai
tags:
- Artificial Intelligence
- Video Summarization
- Productivity
- Education
- Free Tier
website: https://summarizevideo.ai/
---
