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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/contendeo-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/contendeo-app/well-known/contendeo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contendeo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/contendeo-app/hosts/contendeo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contendeo-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/contendeo-app/security/contendeo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contendeo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contendeo.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://contendeo.app/demo
- group: commercial
  title: ''
  type: Pricing
  url: https://contendeo.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contendeo.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contendeo.app/privacy
created: '2026-11-04'
description: Contendeo provides AI-powered video comprehension for Claude, turning video URLs into structured context with transcript, vision, OCR, and chart extraction. It supports YouTube, Instagram, Vimeo, Twitter/X, TikTok, and direct MP4 URLs, offering tools like quick_transcribe, deep_analyze, clip_context, and batch_analyze with credit‑based pricing. Users connect via a custom Claude connector and benefit from free cache hits, auto‑refunds on failures, and scalable credit plans.
image: https://contendeo.app/og-card.png
layout: provider
modified: '2026-11-04'
name: Contendeo
nav: Providers
network: true
overview: 'Contendeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Claude, and Multi-Modal.


  Contendeo''s developer surface includes getting-started guide, pricing, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 11.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Contendeo Domain Security
  slug: contendeo-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: contendeo-app
tags:
- Artificial Intelligence
- Video
- Claude
- Multi-Modal
website: https://contendeo.app/
---
