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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/transcriptmax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/transcriptmax-com/plans/transcriptmax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcriptmax-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/transcriptmax-com/hosts/transcriptmax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcriptmax-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/transcriptmax-com/security/transcriptmax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcriptmax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcriptmax.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://transcriptmax.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcriptmax.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcriptmax.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://transcriptmax.com/register
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.transcriptmax.com/mcp
  - status: 200
    url: https://transcriptmax.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: TranscriptMax provides an AI-powered service that generates transcripts, summaries, and key points from YouTube, Instagram, and TikTok videos. Users can annotate, export in multiple formats, and organize content across projects. The platform offers a free tier with limited daily transcriptions and paid plans for higher volume, longer retention, and additional features such as REST API access and white‑label solutions.
image: https://api.transcriptmax.com/og-image.png
layout: provider
modified: '2026-11-26'
name: TranscriptMax
nav: Providers
network: true
overview: 'TranscriptMax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Transcription, Video, Productivity, and Software-as-a-Service.


  TranscriptMax''s developer surface includes pricing, signup flow, and 7 more developer resources.'
plans:
- name: TranscriptMax Plans Pricing
  plan_count: 3
  slug: transcriptmax-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TranscriptMax Domain Security
  slug: transcriptmax-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: transcriptmax-com
tags:
- Artificial Intelligence
- Transcription
- Video
- Productivity
- Software-as-a-Service
website: https://transcriptmax.com/
---
