---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Glio Agentic Access
  operation_count: 6
  slug: glio-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.glio.io
  baseurl_source: declared
  description: Job creation and status management
  name: Glio Jobs API
  slug: glio-jobs-api
- baseURL: https://api.glio.io
  baseurl_source: declared
  description: Synchronous text generation endpoints
  name: Glio LLM API
  slug: glio-llm-api
arazzos:
- description: Create an AI media-generation job on Glio and poll until it completes, then read the result. Uses Glio's asynchronous job workflow.
  name: Glio - generate media and retrieve result
  slug: glio-generate-media
artifact_total: 13
collections:
- collection_type: open
  name: Glio Jobs API
  slug: open-glio-jobs-api
- collection_type: open
  name: Glio Jobs LLM API
  slug: open-glio-llm-api
common:
- group: commercial
  href: https://artifacts.apis.io/glio/plans/glio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glio-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://glio.io/
- group: other
  href: https://artifacts.apis.io/glio/overlays/glio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/glio-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/glio/security/glio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/glio/agentic-access/glio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/glio/authentication/glio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glio-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://glio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://glio.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.glio.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://glio.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://glio.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://glio.io/app/
- group: operate
  title: ''
  type: Support
  url: https://glio.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glio.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glio.io/legal/privacy
- group: agent
  href: https://artifacts.apis.io/glio/llms/glio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glio-llms.txt
- group: agent
  href: https://artifacts.apis.io/glio/mcp/glio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/glio-mcp.yml
- group: design
  href: https://artifacts.apis.io/glio/errors/glio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glio/conventions/glio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glio-conventions.yml
- group: design
  href: https://artifacts.apis.io/glio/conformance/glio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glio-conformance.yml
- group: design
  href: https://artifacts.apis.io/glio/lifecycle/glio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/glio/data-model/glio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glio-data-model.yml
- group: agent
  href: https://artifacts.apis.io/glio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glio/arazzo/glio-generate-media.yml
  title: Generate media and retrieve result
  type: Arazzo
  url: arazzo/glio-generate-media.yml
created: '2026-07-17'
description: Glio is a unified API for AI media generation that provides a single interface to 90+ models across video, image, audio, and text from providers such as Kling, ByteDance Seedance, Google Veo and Imagen, OpenAI GPT Image, Suno, ElevenLabs, Runway, and Anthropic Claude. Developers create work via an asynchronous job-based workflow (create job, poll, get result), and also call OpenAI-compatible chat-completions and embeddings endpoints synchronously. Billing is pay-per-use in GL tokens (1 GL = $0.01 USD) with no subscriptions or minimums. Surfaced as an a16z portfolio company and enriched from Glio's public developer surface at glio.io / api.glio.io.
finops:
- has_sources: true
  method: derived
  name: Glio Finops
  primary_unit: gl token
  service_category: ''
  slug: glio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glio.png
layout: provider
modified: '2026-07-19'
name: Glio
nav: Providers
network: true
overview: 'Glio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and LLM API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Media Generation, and Video Generation.


  The Glio catalog on APIs.io includes 1 Spectral governance ruleset.


  Glio''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: Glio Plans Pricing
  plan_count: 1
  slug: glio-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Glio API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: glio-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.16
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glio/glio-2026-07-25T215909.png
security:
- kind: authentication
  name: Glio Authentication
  slug: glio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Glio Domain Security
  slug: glio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Call an LLM through Glio (OpenAI-compatible)
  slug: glio-chat-completion
  url: https://artifacts.apis.io/glio/skills/glio-chat-completion.md
- name: Generate AI media with Glio
  slug: glio-generate-media
  url: https://artifacts.apis.io/glio/skills/glio-generate-media.md
slug: glio
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Media Generation
- Video Generation
- Image Generation
- Audio Generation
- Text-to-Speech
- LLM
- Generative AI
- API Aggregator
- Developer Tools
website: https://glio.io/
---
