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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides endpoints to generate music tracks based on user prompts, select genre, mood, tempo, and key, and download MP3 or WAV files. Details are described on the pricing page.
  name: AI Music Generator API
  slug: ai-music-generator-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aimusicgenerator-co/plans/aimusicgenerator-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimusicgenerator-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aimusicgenerator-co/llms/aimusicgenerator-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimusicgenerator-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimusicgenerator-co/well-known/aimusicgenerator-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimusicgenerator-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimusicgenerator-co/hosts/aimusicgenerator-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimusicgenerator-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimusicgenerator-co/vendors/aimusicgenerator-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimusicgenerator-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimusicgenerator.co/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aimusicgenerator.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimusicgenerator.co/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://aimusicgenerator.co/blog
- group: auth
  href: https://artifacts.apis.io/aimusicgenerator-co/security/aimusicgenerator-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimusicgenerator-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimusicgenerator.co
- group: docs
  title: ''
  type: Documentation
  url: https://aimusicgenerator.co/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aimusicgenerator.co/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimusicgenerator.co/mcp
  - status: 200
    url: https://aimusicgenerator.co
  reason: partner-login
  state: gated
created: '2026-12-23'
description: AI Music Generator for Creators provides an AI‑powered music generation service where users describe a track or select genre, mood, tempo and key, then download royalty‑free MP3 or WAV files that can be looped. The platform offers 37 free credits after email verification and supports multiple languages, targeting creators, developers, and content producers seeking instant background music.
image: https://aimusicgenerator.co/og.jpg
layout: provider
modified: '2026-12-23'
name: AI Music Generator for Creators
nav: Providers
network: true
overview: 'AI Music Generator for Creators is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Music, Music Generation, Audio, Creative Tools, and Software-as-a-Service.


  AI Music Generator for Creators'' developer surface includes support, engineering blog, documentation, pricing, and 9 more developer resources.'
plans:
- name: AI Music Generator for Creators Plans Pricing
  plan_count: 6
  slug: aimusicgenerator-co-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Music Generator for Creators Domain Security
  slug: aimusicgenerator-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimusicgenerator-co
tags:
- AI Music
- Music Generation
- Audio
- Creative Tools
- Software-as-a-Service
website: https://aimusicgenerator.co
---
