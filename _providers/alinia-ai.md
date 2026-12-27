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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alinia-ai/security/alinia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alinia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alinia.ai
- group: company
  title: ''
  type: Blog
  url: https://alinia.ai/blog/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alinia.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alinia.ai/privacy-policy-2/
created: '2026-07-17'
description: 'Alinia is an AI compliance and control platform that helps enterprises deploy large language models and AI agents safely and in compliance with regulations, making AI systems "compliant by design" through regulation-informed control layers. The platform is built around three products: an Evaluation Engine that tests AI systems against company policies and regulatory standards (compliance red teaming), Guardrails that enforce compliance in real time — including a proprietary multilingual RAG Guard model that blocks hallucinations and irrelevance — and Monitoring that provides automated auditing, full traceability, and compliance reporting of AI activity. Alinia is model-agnostic and multilingual, targeting financial services, healthcare, and other heavily regulated industries, with named customers including Banco Santander and Origin Financial. The company was co-founded by Ariadna (CEO, previously Head of ML Platform at Twitter and Director of Development at IBM Watson) and
  Carlos (COO, previously AI Counsel at Hugging Face), operates offices in Barcelona, Valencia, New York, and Pittsburgh, and is backed by Speedinvest. Added to the API Evangelist network as a portfolio lead; no public API, OpenAPI, or developer portal is currently published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alinia-ai.png
layout: provider
modified: '2026-07-17'
name: Alinia Ai
nav: Providers
network: true
overview: 'Alinia Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Safety, AI Compliance, and Guardrails.


  Alinia Ai''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 6.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.8
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alinia-ai/alinia-ai-2026-07-25T195624.png
security:
- kind: domain-security
  name: Alinia Ai Domain Security
  slug: alinia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alinia-ai
tags:
- Company
- Artificial Intelligence
- AI Safety
- AI Compliance
- Guardrails
- LLM
- Governance
- Monitoring
- RegTech
website: https://alinia.ai
---
