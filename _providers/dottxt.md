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
  band: agent-ready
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: dottxt Agentic Access
  operation_count: 19
  slug: dottxt-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.dottxt.ai/v1
  baseurl_source: declared
  description: Models available to your API key.
  name: dottxt Models API
  slug: dottxt-models-api
- baseURL: https://api.dottxt.ai/v1
  baseurl_source: declared
  description: 'Process large volumes of requests asynchronously. Batch processing is ideal when you: - Have many requests that don''t need immediate responses - Want to process data in bulk (e.g., embeddings for a do'
  name: dottxt Batches API
  slug: dottxt-batches-api
- baseURL: https://api.dottxt.ai/v1
  baseurl_source: declared
  description: 'Generate vector representations of text. Use embeddings for: - **Semantic search** - find content by meaning, not just keywords - **Clustering** - group similar documents together - **Classification**'
  name: dottxt Embeddings API
  slug: dottxt-embeddings-api
- baseURL: https://api.dottxt.ai/v1
  baseurl_source: declared
  description: 'Upload and manage JSONL files for batch processing. Each line in the file should be a JSON object with: - `custom_id` - your identifier for tracking the request - `method` - HTTP method (POST) - `url`'
  name: dottxt Files API
  slug: dottxt-files-api
- baseURL: https://api.dottxt.ai/v1
  baseurl_source: declared
  description: 'Create model responses with enhanced capabilities. Open Responses compatible endpoint providing advanced features: - **Reasoning models** - Control computational effort with `reasoning` parameter - **'
  name: dottxt Responses API
  slug: dottxt-responses-api-api
- baseURL: https://api.dottxt.ai/v1
  baseurl_source: declared
  description: 'Create model responses for chat conversations. Supports: - **Multi-turn dialogue** with conversation history - **System prompts** to control model behavior - **Tool calling** for function execution an'
  name: dottxt Chat Completions API
  slug: dottxt-chat-completions-api
artifact_total: 13
collections:
- collection_type: open
  name: dottxt Platform Chat API
  slug: open-dottxt-chat-api
- collection_type: open
  name: dottxt Platform Chat Models API
  slug: open-dottxt-models-api
common:
- group: company
  title: ''
  type: Website
  url: https://dottxt.ai/
- group: other
  href: https://artifacts.apis.io/dottxt/overlays/dottxt-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dottxt-platform-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dottxt.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dottxt.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dottxt.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dottxt.ai/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://h1xbpbfsf0w.typeform.com/to/fwQNWmS8
- group: company
  title: ''
  type: Blog
  url: https://blog.dottxt.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dottxt-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dottxt.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dottxt.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dottxt/authentication/dottxt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dottxt-authentication.yml
- group: design
  href: https://artifacts.apis.io/dottxt/conventions/dottxt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dottxt-conventions.yml
- group: design
  href: https://artifacts.apis.io/dottxt/errors/dottxt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dottxt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dottxt/lifecycle/dottxt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dottxt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dottxt/conformance/dottxt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dottxt-conformance.yml
- group: build
  href: https://artifacts.apis.io/dottxt/packages/dottxt-packages.yml
  title: ''
  type: Packages
  url: packages/dottxt-packages.yml
- group: build
  href: https://artifacts.apis.io/dottxt/packages/dottxt-packages.yml
  title: ''
  type: SDKs
  url: packages/dottxt-packages.yml
- group: agent
  href: https://artifacts.apis.io/dottxt/mcp/dottxt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dottxt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dottxt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dottxt/llms/dottxt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dottxt-llms.txt
- group: design
  href: https://artifacts.apis.io/dottxt/data-model/dottxt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dottxt-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dottxt/security/dottxt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dottxt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dottxt/agentic-access/dottxt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dottxt-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dottxt/terms/dottxt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dottxt-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/dottxt/ai-preferences/dottxt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dottxt-ai-preferences.yml
created: '2026-07-17'
description: 'dottxt (styled .txt) is the company behind Outlines, the open-source structured-generation library for LLMs with 65M+ downloads. Its hosted platform API (api.dottxt.ai) is an OpenAI-compatible Chat Completions endpoint that guarantees 100% schema-compliant model output by construction using constrained decoding: pass a JSON Schema via `response_format` and the model produces exactly that shape — no retries, no validation loops, no defensive parsing. Output can be streamed as token deltas (SSE) or field-by-field as RFC 6902 JSON Patch events. dottxt also ships self-hosted, drop-in replacements for vLLM, SGLang and TensorRT-LLM inference servers, and composable libraries (dotjson for JSON Schema, dotgrammar for context-free grammars, dotlambda for function calling). Backed by EQT Ventures and Seedcamp.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dottxt.png
layout: provider
modified: '2026-07-18'
name: dottxt
nav: Providers
network: true
overview: 'dottxt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Models API, Batches API, Embeddings API, and 3 more. Tagged areas include Company, Artificial Intelligence, LLM, Structured Outputs, and JSON Schema.


  The dottxt catalog on APIs.io includes 1 Spectral governance ruleset.


  dottxt''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, authentication, and 20 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: dottxt API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 7
    warn: 5
  slug: dottxt-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dottxt/dottxt-2026-07-25T212322.png
security:
- kind: authentication
  name: dottxt Authentication
  slug: dottxt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: dottxt Domain Security
  slug: dottxt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Extract structured data with dottxt
  slug: dottxt-structured-extraction
  url: https://artifacts.apis.io/dottxt/skills/dottxt-structured-extraction.md
slug: dottxt
tags:
- Company
- Artificial Intelligence
- LLM
- Structured Outputs
- JSON Schema
- Machine Learning
- Developer Tools
- Constrained Decoding
- Inference
website: https://dottxt.ai/
---
