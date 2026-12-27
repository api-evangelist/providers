---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Vocuno AI Music Platform, documented at the developer portal.
  name: Vocuno API
  slug: vocuno-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vocuno-com/plans/vocuno-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vocuno-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vocuno-com/changelog/vocuno-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vocuno-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vocuno-com/llms/vocuno-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vocuno-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vocuno-com/a2a/vocuno-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vocuno-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vocuno-com/well-known/vocuno-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vocuno-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vocuno-com/hosts/vocuno-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vocuno-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vocuno-com/vendors/vocuno-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vocuno-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vocuno.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.vocuno.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vocuno.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://vocuno.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vocuno
- group: auth
  href: https://artifacts.apis.io/vocuno-com/security/vocuno-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vocuno-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vocuno.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vocuno.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://vocuno.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://vocuno.com/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://support.vocuno.com/mcp
  - status: 401
    url: https://vocuno.com/mcp
  - status: 200
    url: https://vocuno.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Vocuno is an AI-powered music platform that enables creators to generate songs, separate stems, convert voices, write lyrics, and distribute tracks to major streaming services. The service offers tools such as AI cover generation, studio production, and marketplace distribution, targeting musicians and content creators seeking an all‑in‑one solution for music creation and publishing.
image: https://vocuno.com/og-image-v2.jpg
layout: provider
modified: '2026-11-28'
name: Vocuno
nav: Providers
network: true
overview: 'Vocuno is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Music, Music Production, Audio Distribution, Creative Tools, and Music AI.


  Vocuno''s developer surface includes changelog, support, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Vocuno Plans Pricing
  plan_count: 3
  slug: vocuno-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 17.9
      score: 16.3
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vocuno Domain Security
  slug: vocuno-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vocuno-com
tags:
- AI Music
- Music Production
- Audio Distribution
- Creative Tools
- Music AI
- Streaming Distribution
website: https://vocuno.com/
---
