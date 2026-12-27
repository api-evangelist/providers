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
api_count: 1
apis:
- description: Gemus AI provides a visual AI workflow platform with an API (MCP) that is currently gated behind authentication.
  name: Gemus AI API
  slug: gemus-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gemus-ai/well-known/gemus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gemus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gemus-ai/hosts/gemus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gemus-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gemus.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://gemus.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gemus.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gemus.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://gemus.ai/auth/signin
- group: auth
  href: https://artifacts.apis.io/gemus-ai/security/gemus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gemus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gemus.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://gemus.ai/api/mcp
  - status: 200
    url: https://gemus.ai/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Gemus AI provides a visual AI workflow platform that enables users to create AI‑powered design processes through an intuitive node‑based canvas. The service offers integration with multiple generative models, allowing for image generation, editing, and automation within a collaborative environment. It targets designers, developers, and creative teams seeking to streamline AI‑enhanced content creation.
image: https://gemus.ai/og-image.png
layout: provider
modified: '2026-11-09'
name: Gemus AI
nav: Providers
network: true
overview: 'Gemus AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Visual AI, Creative Platform, Workflows, Asset Generation, and AI Models.


  Gemus AI''s developer surface includes support, pricing, and 7 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.5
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gemus-ai/gemus-ai-2026-12-08T211547.png
security:
- kind: domain-security
  name: Gemus AI Domain Security
  slug: gemus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gemus-ai
tags:
- Visual AI
- Creative Platform
- Workflows
- Asset Generation
- AI Models
website: https://gemus.ai/
---
