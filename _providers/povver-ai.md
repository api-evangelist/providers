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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/povver-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/povver-ai/llms/povver-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/povver-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/povver-ai/well-known/povver-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/povver-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/povver-ai/hosts/povver-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/povver-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/povver-ai/security/povver-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/povver-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://povver.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://povver.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://povver.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://povver.ai/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://povver.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://povver.ai/tos
coverage:
  checked: '2026-11-21'
  detail: Documentation is available at https://povver.ai/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://povver.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Povver provides AI‑enhanced strength‑training software that adapts workout programs to each user’s logged sets. Users import their training history, and the platform automatically adjusts weight, volume, and deload schedules, offering personalized plans and AI‑driven insights via integrations with Claude, ChatGPT, and Gemini. The service includes a free 30‑day trial with no credit card required and supports iOS apps and CSV imports.
image: https://povver.ai/assets/og-image.png?v=1795029935
layout: provider
modified: '2026-11-21'
name: Povver
nav: Providers
network: true
overview: 'Povver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Strength Training, Workouts, and Health.


  Povver''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Povver Domain Security
  slug: povver-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: povver-ai
tags:
- Fitness
- Artificial Intelligence
- Strength Training
- Workouts
- Health
website: https://povver.ai/
---
