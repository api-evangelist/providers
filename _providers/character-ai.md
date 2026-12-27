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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/character-ai/security/character-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/character-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/character-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/character-ai
- group: company
  title: ''
  type: Website
  url: https://character.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://book.character.ai/
- group: commercial
  href: https://artifacts.apis.io/character-ai/plans/character-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/character-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/character-ai/rate-limits/character-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/character-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/character-ai/finops/character-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/character-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.character.ai/feed
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/character-ai/larch
created: '2026-05-08'
description: Character.AI is a consumer conversational-AI platform that lets users create and chat with AI personas (Characters) via web and mobile apps. Character.AI does not publish a public developer API; product surfaces are accessed through the consumer apps. Community-maintained reverse-engineered clients exist but are unofficial and unsupported.
finops:
- has_sources: true
  method: generated
  name: Character.AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: character-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/character-ai.png
layout: provider
modified: '2026-07-25'
name: Character.AI
nav: Providers
network: true
overview: 'Character.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Chatbots, Personas, and Generative AI.


  Character.AI''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Character.AI Plans Pricing
  plan_count: 3
  slug: character-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Character.AI Rate Limits
  slug: character-ai-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 11.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/character-ai/character-ai-2026-06-20T174219.png
security:
- kind: domain-security
  name: Character.AI Domain Security
  slug: character-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: character-ai
tags:
- Artificial Intelligence
- LLM
- Chatbots
- Personas
- Generative AI
- Consumer
- Conversational AI
website: https://character.ai/
---
