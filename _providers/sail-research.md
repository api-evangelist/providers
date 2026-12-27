---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sailresearch.com/v1
  baseurl_source: declared
  description: Submit and manage batches of requests.
  name: Sail Research Batches API
  phrasing_intents:
  - id: createBatch
    intent: Submit a batch of async requests
    question: How do I send a large number of requests to be processed asynchronously?
  - id: listBatches
    intent: List asynchronous processing batches
    question: Which batch jobs have I submitted for async processing?
  - id: getBatch
    intent: Check a batch's status
    question: Has my batch finished processing yet?
  - id: getBatchRequestResult
    intent: Get one request's result from a batch
    question: Where do I read the result of a single request inside a batch?
  phrasing_ops: 4
  slug: sail-research-batches-api-api
- baseURL: https://api.sailresearch.com/v1
  baseurl_source: declared
  description: OpenAI-compatible Chat Completions API endpoints.
  name: Sail Research Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: sail-research-chat-completions-api-api
- baseURL: https://api.sailresearch.com/v1
  baseurl_source: declared
  description: Anthropic-compatible Messages API endpoints.
  name: Sail Research Messages API
  phrasing_intents:
  - id: createMessage
    intent: Send a message to the model
    question: How do I send a prompt to the model and get a streamed response?
  - id: countMessageTokens
    intent: Count tokens a message would use
    question: How many tokens would a message consume before I send it?
  phrasing_ops: 2
  slug: sail-research-messages-api-api
- baseURL: https://api.sailresearch.com/v1
  baseurl_source: declared
  description: Model discovery endpoints.
  name: Sail Research Models API
  phrasing_intents:
  - id: listModels
    intent: List supported models
    question: Which models does Sail support?
  phrasing_ops: 1
  slug: sail-research-models-api-api
- baseURL: https://api.sailresearch.com/v1
  baseurl_source: declared
  description: OpenAI-compatible Responses API endpoints.
  name: Sail Research Responses API
  phrasing_intents:
  - id: createResponse
    intent: Create a Sail Responses API task
    question: How do I send a prompt to Sail and get a response back?
  - id: getResponse
    intent: Retrieve a Sail responses task
    question: How do I fetch the result of a Sail responses task I created?
  phrasing_ops: 2
  slug: sail-research-responses-api-api
artifact_total: 21
asyncapis:
- description: ''
  name: Sail Research Webhooks
  slug: sail-research-webhooks
collections:
- collection_type: open
  name: Sail Batches API API
  slug: open-sail-research-batches-api-api
- collection_type: open
  name: Sail Batches API Chat Completions API API
  slug: open-sail-research-chat-completions-api-api
- collection_type: open
  name: Sail Batches API Messages API API
  slug: open-sail-research-messages-api-api
- collection_type: open
  name: Sail Batches API Models API API
  slug: open-sail-research-models-api-api
- collection_type: open
  name: Sail Batches API Responses API API
  slug: open-sail-research-responses-api-api
common:
- group: commercial
  href: https://artifacts.apis.io/sail-research/plans/sail-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sail-research-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sail-research/capabilities/sail-research-capability-edges.yml
  title: Sail Research Business Capability Map
  type: CapabilityMap
  url: capabilities/sail-research-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sailresearch.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sailresearch.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sailresearch.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sailresearch.com/api-reference/chat-completions-api/create-a-chat-completion
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sailresearch.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.sailresearch.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.sailresearch.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sailresearch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sailresearch.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.sailresearch.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sailresearch
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sailresearch.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sailresearch.com
- group: docs
  href: https://artifacts.apis.io/sail-research/openapi/_original/sail-research-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/sail-research-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/sail-research/authentication/sail-research-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sail-research-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sail-research/security/sail-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sail-research-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sail-research/llms/sail-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sail-research-llms.txt
- group: agent
  href: https://artifacts.apis.io/sail-research/mcp/sail-research-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sail-research-mcp.yml
- group: build
  href: https://artifacts.apis.io/sail-research/packages/sail-research-packages.yml
  title: ''
  type: Packages
  url: packages/sail-research-packages.yml
- group: build
  href: https://artifacts.apis.io/sail-research/packages/sail-research-packages.yml
  title: ''
  type: SDKs
  url: packages/sail-research-packages.yml
- group: build
  href: https://artifacts.apis.io/sail-research/cli/sail-research-cli.yml
  title: ''
  type: CLI
  url: cli/sail-research-cli.yml
- group: design
  href: https://artifacts.apis.io/sail-research/conventions/sail-research-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sail-research-conventions.yml
- group: design
  href: https://artifacts.apis.io/sail-research/conventions/sail-research-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sail-research-conventions.yml
- group: design
  href: https://artifacts.apis.io/sail-research/errors/sail-research-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sail-research-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sail-research/lifecycle/sail-research-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sail-research-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sail-research/conformance/sail-research-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sail-research-conformance.yml
- group: design
  href: https://artifacts.apis.io/sail-research/asyncapi/sail-research-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sail-research-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sail-research/data-model/sail-research-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sail-research-data-model.yml
- group: other
  href: https://artifacts.apis.io/sail-research/overlays/sail-research-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sail-research-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sail-research/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sailresearchco
- group: commercial
  href: https://artifacts.apis.io/sail-research/terms/sail-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sail-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sail-research/privacy/sail-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sail-research-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sail-research/compliance/sail-research-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sail-research-compliance.yml
- group: other
  href: https://artifacts.apis.io/sail-research/eligibility/sail-research-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sail-research-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sail-research/ai-preferences/sail-research-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sail-research-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sail-research/data-license/sail-research-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sail-research-data-license.yml
created: '2026-07-17'
description: 'Sail Research provides infrastructure for long-horizon agents: cost-efficient inference for leading open-source models (GLM, DeepSeek, Kimi, Nemotron and others) run on demand. Its API is OpenAI- and Anthropic-compatible (Chat Completions, Responses, Messages, Batches), so existing clients migrate by changing the base URL and key. Completion windows (asap/priority/standard/flex) trade latency for lower per-token price for background and agentic workloads, and Sailboxes provide full persistent VMs for long-running agents. Sail raised $80M and is backed by Kleiner Perkins. This profile was enriched by the API Evangelist pipeline from Sail''s public OpenAPI, docs, SDKs, CLI, and MCP surface.'
finops:
- has_sources: true
  method: derived
  name: Sail Research Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: sail-research-finops
  template: false
image: https://www.sailresearch.com/og-image.png
layout: provider
mcp_servers:
- description: Sail's hosted documentation MCP server. Connects agents/IDEs to Sail's docs so they can answer questions about models, pricing, completion windows, Sailbox setup and execution, and the platform in gen
  name: Sail Research MCP Server
  slug: sail-docs
modified: '2026-09-16'
name: Sail Research
nav: Providers
network: true
overview: 'Sail Research publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batches API, Chat Completions API, Messages API, and 2 more. Tagged areas include Company, Artificial Intelligence, LLM, Inference, and Agents.


  The Sail Research catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sail Research''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, authentication, and 32 more developer resources.'
plans:
- name: Sail Research Plans Pricing
  plan_count: 7
  slug: sail-research-plans-pricing
- name: Sail Research Price Estimates
  plan_count: 0
  slug: sail-research-price-estimates
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Sail Research API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 3
  slug: sail-research-rules
score:
  band: strong
  composite: 59.3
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
    base: 59.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.33
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 59.5
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 31.0
  previous_composite: 59.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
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
screenshot: https://apis.io/screenshots/sail-research/sail-research-2026-08-17T081712.png
security:
- kind: authentication
  name: Sail Research Authentication
  slug: sail-research-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sail Research Domain Security
  slug: sail-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Call Sail with the Anthropic Messages API
  slug: sail-research-anthropic-messages
  url: https://artifacts.apis.io/sail-research/skills/sail-research-anthropic-messages.md
- name: Run batch inference at scale on Sail
  slug: sail-research-batch-inference
  url: https://artifacts.apis.io/sail-research/skills/sail-research-batch-inference.md
- name: Run a background agent response on Sail
  slug: sail-research-run-background-response
  url: https://artifacts.apis.io/sail-research/skills/sail-research-run-background-response.md
slug: sail-research
tags:
- Company
- Artificial Intelligence
- LLM
- Inference
- Agents
- Machine Learning
- Developer Tools
- Open Source Models
- Infrastructure
website: https://www.sailresearch.com/
---
