---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Baseten Agentic Access
  operation_count: 34
  slug: baseten-agentic-access
  summary_line: 34 operations · 28 acting
api_count: 3
apis:
- description: Deployment management, async/queued inference, chain calls (multi-model workflows), training, dedicated-deployment lifecycle, async result polling, and webhook delivery.
  name: Baseten Management & Async API
  slug: management
- baseURL: https://inference.baseten.co/v1
  baseurl_source: declared
  description: The Chat Completions API from Baseten — 1 operation(s) for chat completions.
  name: Baseten Chat Completions API
  slug: baseten-chat-completions-api
- baseURL: https://inference.baseten.co/v1
  baseurl_source: declared
  description: The Messages API from Baseten — 1 operation(s) for messages.
  name: Baseten Messages API
  slug: baseten-messages-api
- baseURL: https://api.baseten.co
  baseurl_source: declared
  description: The Async Request API from Baseten, for async request.
  name: Baseten Async Request API
  slug: baseten-async-request-api
- baseURL: https://api.baseten.co
  baseurl_source: declared
  description: Endpoints that use path-based routing (e.g. `/production/predict`, `/environments/{env_name}/predict`). Only available on standard hostnames (`model-{model_id}.api.baseten.co`), not regional hostnames
  name: Baseten Non Regional API
  slug: baseten-non-regional-api
- baseURL: https://api.baseten.co
  baseurl_source: declared
  description: Endpoints that use bare paths (e.g. `/predict`, `/wake`). Only available on regional hostnames (`model-{model_id}-{env_name}.api.baseten.co`), where the environment is determined by the hostname.
  name: Baseten Regional API
  slug: baseten-regional-api
artifact_total: 63
collections:
- collection_type: open
  name: Baseten LLM Inference Chat Completions API
  slug: open-baseten-chat-completions-api
- collection_type: open
  name: Baseten LLM Inference API
  slug: open-baseten-llm
- collection_type: open
  name: Baseten LLM Inference Chat Completions Messages API
  slug: open-baseten-messages-api
- collection_type: open
  name: Baseten Anthropic-Compatible Inference API
  slug: open-baseten-messages
common:
- group: other
  href: https://artifacts.apis.io/baseten/capabilities/baseten-capability-edges.yml
  title: Baseten Business Capability Map
  type: CapabilityMap
  url: capabilities/baseten-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/baseten/agentic-access/baseten-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/baseten-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/baseten/security/baseten-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/baseten-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/baseten/security/baseten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baseten-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/baseten/authentication/baseten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baseten-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/basetenlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/baseten
- group: company
  title: ''
  type: Website
  url: https://www.baseten.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.baseten.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.baseten.co/pricing/
- group: commercial
  href: https://artifacts.apis.io/baseten/plans/baseten-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baseten-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/baseten/rate-limits/baseten-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/baseten-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/baseten/finops/baseten-finops.yml
  title: ''
  type: FinOps
  url: finops/baseten-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.baseten.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.baseten.co/blog/
- group: other
  href: https://artifacts.apis.io/baseten/compliance/baseten-compliance.yml
  title: ''
  type: Attestations
  url: compliance/baseten-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basetenlabs/baseten-skills
created: '2026-05-08'
description: Baseten is a production inference platform for deploying and serving custom and pre-trained ML models. Offers a Model APIs catalog with OpenAI-compatible endpoints (DeepSeek, Qwen, GLM, Nemotron), dedicated deployments via Truss, autoscaling GPU compute, async/queue inference, training, chains (multi-model workflows), and management APIs.
finops:
- has_sources: true
  method: generated
  name: Baseten Finops
  primary_unit: ''
  service_category: AI
  slug: baseten-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/baseten.png
json_schemas:
- name: ChatCompletionContentPartImageParam
  property_count: 2
  slug: baseten-chatcompletioncontentpartimageparam
- name: ChatCompletionContentPartInputAudioParam
  property_count: 2
  slug: baseten-chatcompletioncontentpartinputaudioparam
- name: ChatCompletionContentPartTextParam
  property_count: 2
  slug: baseten-chatcompletioncontentparttextparam
- name: ChatCompletionLogProb
  property_count: 3
  slug: baseten-chatcompletionlogprob
- name: ChatCompletionLogProbs
  property_count: 1
  slug: baseten-chatcompletionlogprobs
- name: ChatCompletionLogProbsContent
  property_count: 4
  slug: baseten-chatcompletionlogprobscontent
- name: ChatCompletionMessage
  property_count: 5
  slug: baseten-chatcompletionmessage
- name: ChatCompletionMessageToolCallParam
  property_count: 4
  slug: baseten-chatcompletionmessagetoolcallparam
- name: ChatCompletionNamedFunction
  property_count: 1
  slug: baseten-chatcompletionnamedfunction
- name: ChatCompletionNamedToolChoiceParam
  property_count: 2
  slug: baseten-chatcompletionnamedtoolchoiceparam
- name: ChatCompletionRequest
  property_count: 43
  slug: baseten-chatcompletionrequest
- name: ChatCompletionStreamResponse
  property_count: 6
  slug: baseten-chatcompletionresponse
- name: ChatCompletionResponseStreamChoice
  property_count: 5
  slug: baseten-chatcompletionresponsestreamchoice
- name: ChatCompletionToolsParam
  property_count: 2
  slug: baseten-chatcompletiontoolsparam
- name: CompletionTokensDetails
  property_count: 4
  slug: baseten-completiontokensdetails
- name: DeltaMessage
  property_count: 3
  slug: baseten-deltamessage
- name: DisaggregatedParams
  property_count: 7
  slug: baseten-disaggregatedparams
- name: File
  property_count: 2
  slug: baseten-file
- name: FileFile
  property_count: 3
  slug: baseten-filefile
- name: Function
  property_count: 2
  slug: baseten-function
- name: FunctionCall
  property_count: 2
  slug: baseten-functioncall
- name: FunctionDefinition
  property_count: 4
  slug: baseten-functiondefinition
- name: ImageURL
  property_count: 2
  slug: baseten-imageurl
- name: InputAudio
  property_count: 2
  slug: baseten-inputaudio
- name: InputMessage
  property_count: 2
  slug: baseten-inputmessage
- name: JsonSchema
  property_count: 4
  slug: baseten-jsonschema
- name: MessagesRequest
  property_count: 12
  slug: baseten-messagesrequest
- name: MessagesResponse
  property_count: 8
  slug: baseten-messagesresponse
- name: PromptTokensDetails
  property_count: 2
  slug: baseten-prompttokensdetails
- name: ResponseFormatGrammar
  property_count: 2
  slug: baseten-responseformatgrammar
- name: ResponseFormatJson
  property_count: 2
  slug: baseten-responseformatjson
- name: ResponseFormatJsonObject
  property_count: 1
  slug: baseten-responseformatjsonobject
- name: ResponseFormatStructuralTag
  property_count: 2
  slug: baseten-responseformatstructuraltag
- name: ResponseFormatText
  property_count: 1
  slug: baseten-responseformattext
- name: StreamOptions
  property_count: 2
  slug: baseten-streamoptions
- name: TextBlock
  property_count: 2
  slug: baseten-textblock
- name: ToolCall
  property_count: 4
  slug: baseten-toolcall
- name: ToolChoice
  property_count: 0
  slug: baseten-toolchoice
- name: ToolDefinition
  property_count: 3
  slug: baseten-tooldefinition
- name: ToolResultBlock
  property_count: 4
  slug: baseten-toolresultblock
- name: ToolUseBlock
  property_count: 4
  slug: baseten-tooluseblock
- name: Usage
  property_count: 2
  slug: baseten-usage
- name: UsageInfo
  property_count: 5
  slug: baseten-usageinfo
json_structures:
- name: Baseten Structure
  property_count: 0
  slug: baseten-structure
layout: provider
mcp_servers:
- description: Remote MCP server at docs.baseten.co over HTTP.
  name: Baseten MCP Server
  slug: baseten
modified: '2026-05-19'
name: Baseten
nav: Providers
network: true
overview: 'Baseten publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Chat Completions API, Messages API, Async Request API, and 3 more. Tagged areas include Artificial Intelligence, Machine Learning, Inference, Deployment, and MLOps.


  The Baseten catalog on APIs.io includes 1 Spectral governance ruleset.


  Baseten''s developer surface includes authentication, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Baseten Plans Pricing
  plan_count: 1
  slug: baseten-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Baseten Rate Limits
  slug: baseten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Baseten — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: baseten-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 58.2
    developer_ergonomics: 29.5
    discoverability: 80.0
    operational_transparency: 9.5
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/baseten/baseten-2026-06-20T173126.png
security:
- kind: authentication
  name: Baseten Authentication
  slug: baseten-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Baseten Domain Security
  slug: baseten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Baseten Trust Center
  slug: baseten-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR, CSA STAR
slug: baseten
tags:
- Artificial Intelligence
- Machine Learning
- Inference
- Deployment
- MLOps
- OpenAI-Compatible
- Anthropic Compatible
- Truss
website: https://www.baseten.co/
---
