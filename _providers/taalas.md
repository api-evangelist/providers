---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Taalas Agentic Access
  operation_count: 6
  slug: taalas-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.taalas.com
  baseurl_source: declared
  description: 'Taalas-native REST interface for running inference against the HC1 hardcore-model silicon. Three operations: a public /health probe reporting server status, queue depth and the currently loaded LoRA a'
  name: Taalas API
  slug: taalas-api
- baseURL: https://api.taalas.com
  baseurl_source: declared
  description: The Models API from Taalas — 1 operation(s) for models.
  name: Taalas Models API
  slug: taalas-models-api
- baseURL: https://api.taalas.com
  baseurl_source: declared
  description: The Monitoring API from Taalas — 1 operation(s) for monitoring.
  name: Taalas Monitoring API
  slug: taalas-monitoring-api
artifact_total: 13
collections:
- collection_type: open
  name: Taalas API
  slug: open-taalas-inference-api
- collection_type: open
  name: Taalas API — v1
  slug: open-taalas-inference-v1-api
- collection_type: open
  name: Taalas Models API
  slug: open-taalas-models-api
- collection_type: open
  name: Taalas Monitoring API
  slug: open-taalas-monitoring-api
common:
- group: company
  title: ''
  type: Website
  url: https://taalas.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.taalas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.taalas.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.taalas.com/v1/docs
- group: start
  title: ''
  type: SignUp
  url: https://taalas.com/api-request-form/
- group: operate
  title: ''
  type: Support
  url: https://api.taalas.com/bug-report
- group: company
  title: ''
  type: Blog
  url: https://taalas.com/mission-log/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taalas.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taalas.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taalas.com/privacy-policy/
- group: other
  title: ''
  type: Products
  url: https://taalas.com/products/
- group: company
  title: ''
  type: Careers
  url: https://taalas.com/position/
- group: start
  title: ''
  type: Demo
  url: https://chatjimmy.ai/
- group: auth
  href: https://artifacts.apis.io/taalas/authentication/taalas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taalas-authentication.yml
- group: design
  href: https://artifacts.apis.io/taalas/conventions/taalas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taalas-conventions.yml
- group: design
  href: https://artifacts.apis.io/taalas/errors/taalas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taalas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taalas/data-model/taalas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taalas-data-model.yml
- group: design
  href: https://artifacts.apis.io/taalas/lifecycle/taalas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taalas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taalas/conformance/taalas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taalas-conformance.yml
- group: build
  href: https://artifacts.apis.io/taalas/packages/taalas-packages.yml
  title: ''
  type: Packages
  url: packages/taalas-packages.yml
- group: agent
  href: https://artifacts.apis.io/taalas/well-known/taalas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taalas-well-known.yml
- group: agent
  href: https://artifacts.apis.io/taalas/llms/taalas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taalas-llms.txt
- group: agent
  href: https://artifacts.apis.io/taalas/mcp/taalas-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/taalas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/taalas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/taalas/security/taalas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taalas-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/taalas/agentic-access/taalas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taalas-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/taalas/terms/taalas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taalas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taalas/privacy/taalas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taalas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taalas/eligibility/taalas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taalas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/taalas/ai-preferences/taalas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/taalas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/taalas/data-license/taalas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taalas-data-license.yml
created: '2026-08-02'
description: 'Taalas is a Toronto-based semiconductor company building "Hardcore Models" — AI models etched directly into custom silicon rather than executed as software on general-purpose GPUs, under the tagline "The Model is The Computer." Its first product, the HC1 technology demonstrator, hard-wires Meta''s Llama 3.1 8B into an 815mm2 / 53-billion-transistor die on TSMC''s 6nm process and is publicly demonstrated through the ChatJimmy chatbot. Taalas exposes that silicon to developers through a hosted inference REST API at api.taalas.com, which publishes two OpenAPI 3.1.0 contracts: a root API with health, model-info and a Taalas-native /generate operation, and an OpenAI-compatible /v1 surface with /v1/completions and /v1/chat/completions. Access is by bearer API key issued through an application form; applications are currently closed due to demand.'
image: https://taalas.com/h-content/uploads/2024/01/cropped-favicon-192x192.png
layout: provider
modified: '2026-08-02'
name: Taalas
nav: Providers
network: true
overview: 'Taalas publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Models API, Monitoring API, and 1 more. Tagged areas include Company, Artificial Intelligence, Inference, Semiconductors, and AI Accelerators.


  The Taalas catalog on APIs.io includes 1 Spectral governance ruleset.


  Taalas'' developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, and 25 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Taalas API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: taalas-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.23
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taalas/taalas-2026-09-02T161654.png
security:
- kind: authentication
  name: Taalas Authentication
  slug: taalas-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Taalas Domain Security
  slug: taalas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Generate text with the Taalas-native /generate operation
  slug: taalas-native-generate
  url: https://artifacts.apis.io/taalas/skills/taalas-native-generate.md
- name: Run chat completions on Taalas HC1 silicon
  slug: taalas-openai-compatible-chat
  url: https://artifacts.apis.io/taalas/skills/taalas-openai-compatible-chat.md
slug: taalas
tags:
- Company
- Artificial Intelligence
- Inference
- Semiconductors
- AI Accelerators
- LLM
- Llama
- OpenAI-Compatible
- Hardware
- Deep Tech
website: https://taalas.com/
---
