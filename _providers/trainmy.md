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
api_count: 1
apis:
- description: API integration page providing developer information.
  name: TrainMyAI API
  slug: trainmyai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/trainmy/hosts/trainmy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trainmy-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://trainmy.ai/management/
- group: auth
  href: https://artifacts.apis.io/trainmy/security/trainmy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainmy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trainmy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://trainmy.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://trainmy.ai/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trainmy.ai/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/trainmy/terms/trainmy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trainmy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trainmy/eligibility/trainmy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trainmy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trainmy/ai-preferences/trainmy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trainmy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trainmy/data-license/trainmy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trainmy-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: API reference page returns HTML with no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://trainmy.ai/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: TrainMyAI provides a complete solution for building Retrieval Augmented Generation (RAG) AI chatbots. It offers customizable AI chatbot deployment on-premise or cloud, with integrations for WhatsApp, web, and private APIs. Features include fine-grained user management, usage history, and secure private data handling. The platform supports multiple language models and offers extensive documentation and API access for developers.
layout: provider
modified: '2026-10-19'
name: TrainMyAI
nav: Providers
network: true
overview: 'TrainMyAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Chatbots, RAG, and Platform.


  TrainMyAI''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/trainmy/trainmy-2026-11-03T145005.png
security:
- kind: domain-security
  name: TrainMyAI Domain Security
  slug: trainmy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trainmy
tags:
- Company
- Artificial Intelligence
- Chatbots
- RAG
- Platform
website: https://trainmy.ai/
---
