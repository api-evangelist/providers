---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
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
api_count: 2
apis:
- description: Conceptual (modeled) surface for Phind's AI answer engine - the developer-focused conversational search that powered phind.com and the VS Code extension. Phind never published an official public or pa
  name: Phind AI Answer Engine
  provenance: unpublished
  slug: phind-ai-answer-engine
- description: Phind's genuinely public developer artifacts - open-weight models published to the Phind organization on Hugging Face. These include the code models Phind-CodeLlama-34B-v1, Phind-CodeLlama-34B-v2, and
  name: Phind Open-Weight Models
  provenance: modeled
  slug: phind-open-weight-models
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/phind/security/phind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phind-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/phind/plans/phind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phind-plans-pricing.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phind
- group: company
  title: ''
  type: Website
  url: https://www.phind.com
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/Phind
- group: company
  title: ''
  type: CrunchBase
  url: https://www.crunchbase.com/organization/phind
created: '2026-07-11'
description: Phind was an AI answer engine and coding assistant built for developers, offering conversational, multi-step technical search on the web and through a VS Code extension. Founded in 2022 by Michael Royzen and Justin Wei (Y Combinator S22), Phind trained its own code models and briefly held the top-ranked open-source coding model on Hugging Face. The phind.com product was a consumer/subscription service and never shipped an official public or partner developer API - the only genuinely public developer artifacts were its open-weight models on Hugging Face (Phind-CodeLlama-34B v1/v2, Python-v1, and later Phind-70B). Community "Phind API" projects on GitHub and RapidAPI are unofficial reverse-engineered wrappers, not an official interface. Phind shut down on January 16, 2026; Pro subscribers received prorated refunds and could export chat history through January 30, 2026 before servers were wiped. This entry is a historical record; API surfaces are modeled, not officially documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phind.png
layout: provider
modified: '2026-07-11'
name: Phind
nav: Providers
network: true
overview: Phind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Coding Assistant, AI Search, Developer Tools, LLM, and Answer Engine.
plans:
- name: Phind Plans Pricing
  plan_count: 5
  slug: phind-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phind/phind-2026-10-11T192146.png
security:
- kind: domain-security
  name: Phind Domain Security
  slug: phind-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: phind
tags:
- AI Coding Assistant
- AI Search
- Developer Tools
- LLM
- Answer Engine
- Open Weights
- Discontinued
- Defunct
- Foundation Models
website: https://www.phind.com
---
