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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Giggy provides text-to-speech and speech-to-text APIs for applications and voice agents.
  name: Giggy Speech API
  slug: giggy-speech-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/giggy-ai/plans/giggy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giggy-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/giggy-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/giggy-ai/conformance/giggy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giggy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/giggy-ai/llms/giggy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giggy-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/giggy-ai/hosts/giggy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giggy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/giggy-ai/vendors/giggy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giggy-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/giggy-ai/packages/giggy-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/giggy-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/giggy-ai/packages/giggy-ai-packages.yml
  title: ''
  type: Packages
  url: packages/giggy-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://giggy.ai/status
- group: start
  title: ''
  type: GettingStarted
  url: https://giggy.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://giggy.ai/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/giggy-ai/security/giggy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giggy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giggy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://giggy.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://giggy.ai/pricing
- group: commercial
  title: ''
  type: Terms
  url: https://giggy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giggy.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://giggy.ai/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://giggy.ai/v1/openapi.json
  - status: null
    url: https://api.giggy.ai/v1/openapi.json
  - status: 401
    url: https://giggy.ai/mcp
  - status: 200
    url: https://giggy.ai/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Giggy provides AI-powered voice generation and speech-to-text services, offering free batch processing within request and queue limits, as well as paid prepaid credit options for high‑volume text‑to‑speech, streaming, and transcription. The platform supports voice design, cloning, and vocal separation, targeting developers and creators needing scalable, cost‑effective audio AI solutions.
image: https://giggy.ai/logo512.png
layout: provider
modified: '2026-11-10'
name: Giggy
nav: Providers
network: true
overview: 'Giggy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Speech, Text-to-Speech, and Transcription.


  Giggy''s developer surface includes getting-started guide, API reference, documentation, pricing, terms of service, engineering blog, and 12 more developer resources.'
plans:
- name: Giggy Plans Pricing
  plan_count: 20
  slug: giggy-ai-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 17.9
      score: 10.9
      weight: 0.15
    base: 26.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/giggy-ai/giggy-ai-2026-12-08T212341.png
security:
- kind: domain-security
  name: Giggy Domain Security
  slug: giggy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: giggy-ai
tags:
- Artificial Intelligence
- Voice
- Speech
- Text-to-Speech
- Transcription
website: https://giggy.ai/
---
