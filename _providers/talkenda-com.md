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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/talkenda-com/well-known/talkenda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talkenda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/talkenda-com/hosts/talkenda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talkenda-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://talkenda.com/status
- group: auth
  href: https://artifacts.apis.io/talkenda-com/security/talkenda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkenda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talkenda.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://talkenda.com/api/mcp
  - status: 200
    url: https://talkenda.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Talkenda provides AI-powered meeting transcription and summarization services. Users can record meetings via a bot, upload audio files, or use a microphone to capture conversations. The platform generates accurate transcripts, extracts key tasks, and creates concise summaries. It offers a free tier with 120 minutes of transcription per month and supports multiple languages. The service is designed for teams and individuals seeking automated note‑taking and actionable insights from their discussions.
image: https://talkenda.com/opengraph-image-pwu6ef?e82eccf8c6a83b8b
layout: provider
modified: '2026-11-26'
name: Talkenda
nav: Providers
network: true
overview: Talkenda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 0
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 5.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 14.3
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talkenda Domain Security
  slug: talkenda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: talkenda-com
tags:
- Company
website: https://talkenda.com/
---
