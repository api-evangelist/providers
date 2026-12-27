---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ethereum-compatible JSON-RPC endpoint for the 0G Chain mainnet ("Aristotle", chain ID 16661), an AI-focused Layer 1 with sub-second finality. Standard EVM methods (eth_chainId, eth_call, eth_sendRawTr
  name: 0G Chain JSON-RPC
  slug: 0g-chain-json-rpc
- description: gRPC surface for the 0G data-availability layer. The Disperser service accepts blobs asynchronously (DisperseBlob), exposes polling for processing state (GetBlobStatus) and retrieval of a previously d
  name: 0G DA (Data Availability) gRPC
  slug: 0g-da-data-availability-grpc
- description: 'Indexer service for the 0G Storage network. It locates the storage nodes holding a file''s segments, brokers uploads and downloads addressed by Merkle root hash, and handles the on-chain Flow contract '
  name: 0G Storage Indexer
  slug: 0g-storage-indexer
- baseURL: https://router-api.0g.ai/v1
  baseurl_source: declared
  description: The Account API from 0G Labs — 5 operation(s) for account.
  name: 0G Labs Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account metadata
    question: When was my account created and onboarded?
  - id: getAccountFunds
    intent: Get my net spendable funds
    question: How much can I spend right now, including on-chain balance?
  - id: getAccountUsageDaily
    intent: Get daily usage by day
    question: How much did I use each day this month?
  - id: getAccountUsageHistory
    intent: Get my usage history
    question: What has my account used over time?
  - id: getAccountUsageStats
    intent: Get aggregated usage stats
    question: What are my total usage totals for a date range?
  phrasing_ops: 5
  slug: 0g-labs-account-api
- baseURL: https://router-api.0g.ai/v1
  baseurl_source: declared
  description: The API Key API from 0G Labs — 2 operation(s) for api key.
  name: 0G Labs API Key API
  phrasing_intents:
  - id: getApiKeys
    intent: List my API keys
    question: Which API keys have I created for my LLM service access?
  - id: postApiKeys
    intent: Create an API key for LLM service access
    question: How do I create an API key that can only call certain models?
  - id: deleteApiKeysByKeyId
    intent: Revoke an API key
    question: How do I revoke an API key I no longer trust?
  - id: patchApiKeysByKeyId
    intent: Update an API key
    question: Can I change the credit limit or reset period of an existing API key?
  phrasing_ops: 4
  slug: 0g-labs-api-key-api
- baseURL: https://router-api.0g.ai/v1
  baseurl_source: declared
  description: The Inference API from 0G Labs — 11 operation(s) for inference.
  name: 0G Labs Inference API
  phrasing_intents:
  - id: postAsyncImagesEdits
    intent: Submit an async image edit job
    question: How do I send a prompt to edit an existing image asynchronously?
  - id: postAsyncImagesGenerations
    intent: Submit an async image generation job
    question: How do I generate an image from a text prompt?
  - id: postAudioTranscriptions
    intent: Transcribe audio to text
    question: How do I transcribe a voice recording into text?
  - id: postChatCompletions
    intent: Send a chat completion request
    question: How do I send a chat request to an AI model through 0G Router?
  - id: postImagesEdits
    intent: Edit an image with AI
    question: How do I inpaint or vary an existing image with AI?
  - id: postImagesGenerations
    intent: Generate images with AI
    question: How do I generate images from a text prompt?
  - id: postMessages
    intent: Send an Anthropic chat request
    question: How do I send a chat request in the Anthropic Messages API format?
  - id: postRoutingPreview
    intent: Preview which provider would be selected
    question: Which provider would 0G Router pick for my request without routing it?
  phrasing_ops: 11
  slug: 0g-labs-inference-api
- baseURL: https://router-api.0g.ai/v1
  baseurl_source: declared
  description: The Models API from 0G Labs — 1 operation(s) for models.
  name: 0G Labs Models API
  phrasing_intents:
  - id: getModels
    intent: List available AI models
    question: Which AI models can I call through the 0G Router?
  phrasing_ops: 1
  slug: 0g-labs-models-api
- baseURL: https://router-api.0g.ai/v1
  baseurl_source: declared
  description: The Provider API from 0G Labs — 1 operation(s) for provider.
  name: 0G Labs Provider API
  phrasing_intents:
  - id: getProviders
    intent: List TEE-acknowledged compute providers
    question: Which trusted compute providers are available for my model?
  phrasing_ops: 1
  slug: 0g-labs-provider-api
- baseURL: https://router-api.0g.ai/v1
  baseurl_source: declared
  description: The Service Types API from 0G Labs — 1 operation(s) for service types.
  name: 0G Labs Service Types API
  phrasing_intents:
  - id: getServiceTypes
    intent: List service types available to route to
    question: Which service types can I route requests to?
  phrasing_ops: 1
  slug: 0g-labs-service-types-api
artifact_total: 19
collections:
- collection_type: open
  name: 0G Router Account API
  slug: open-0g-labs-account-api
- collection_type: open
  name: 0G Router API Key API
  slug: open-0g-labs-api-key-api
- collection_type: open
  name: 0G Router Inference API
  slug: open-0g-labs-inference-api
- collection_type: open
  name: 0G Router Models API
  slug: open-0g-labs-models-api
- collection_type: open
  name: 0G Router Provider API
  slug: open-0g-labs-provider-api
- collection_type: open
  name: 0G Router Service Types API
  slug: open-0g-labs-service-types-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://0g.ai/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/0g-labs/capabilities/0g-labs-capability-edges.yml
  title: 0G Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/0g-labs-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/0gfoundation/0g-da-client/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/0gfoundation/0g-da-client/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/0gfoundation/0g-da-client/blob/main/contributing.md
- group: company
  title: ''
  type: Website
  url: https://0g.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://build.0g.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.0g.ai
- group: docs
  title: ''
  type: APIReference
  url: https://0gfoundation.github.io/0g-router/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.0g.ai/developer-hub/getting-started
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/0glabs
- group: company
  title: ''
  type: Blog
  url: https://0g.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0gfoundation
- group: operate
  title: ''
  type: StatusPage
  url: https://status.0g.ai
- group: start
  title: ''
  type: SignUp
  url: https://pc.0g.ai
- group: start
  title: ''
  type: Login
  url: https://pc.0g.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://0g.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://0g.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/0g-labs/llms/0g-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/0g-labs-llms.txt
- group: docs
  href: https://artifacts.apis.io/0g-labs/openapi/_original/0g-labs-router-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/0g-labs-router-openapi.yml
- group: build
  href: https://artifacts.apis.io/0g-labs/packages/0g-labs-packages.yml
  title: ''
  type: Packages
  url: packages/0g-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/0g-labs/packages/0g-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/0g-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/0g-labs/cli/0g-labs-cli.yml
  title: ''
  type: CLI
  url: cli/0g-labs-cli.yml
- group: auth
  href: https://artifacts.apis.io/0g-labs/authentication/0g-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/0g-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/conventions/0g-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/0g-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/conventions/0g-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/0g-labs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/0g-labs/rate-limits/0g-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/0g-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/errors/0g-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/0g-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/lifecycle/0g-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/0g-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/0g-labs/lifecycle/0g-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/0g-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/conformance/0g-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/0g-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/data-model/0g-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/0g-labs-data-model.yml
- group: start
  href: https://artifacts.apis.io/0g-labs/sandbox/0g-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/0g-labs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/0g-labs/well-known/0g-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/0g-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/0g-labs/security/0g-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/0g-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/0g-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/0g-labs/mcp/0g-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/0g-labs-mcp.yml
- group: build
  href: https://artifacts.apis.io/0g-labs/mcp/0g-labs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/0g-labs-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/0g-labs/overlays/0g-labs-router-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/0g-labs-router-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/0g-labs/changelog/0g-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/0g-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/0g-labs/components/0g-labs-components.yml
  title: ''
  type: Components
  url: components/0g-labs-components.yml
- group: other
  href: https://artifacts.apis.io/0g-labs/grpc/0g-labs-da-disperser.proto
  title: ''
  type: Protobuf
  url: grpc/0g-labs-da-disperser.proto
- group: other
  title: ''
  type: Explorer
  url: https://chainscan.0g.ai
- group: other
  title: ''
  type: Faucet
  url: https://faucet.0g.ai
- group: other
  title: ''
  type: Whitepaper
  url: https://cdn.jsdelivr.net/gh/0glabs/0g-doc/static/whitepaper.pdf
- group: commercial
  href: https://artifacts.apis.io/0g-labs/terms/0g-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/0g-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/0g-labs/privacy/0g-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/0g-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/0g-labs/eligibility/0g-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/0g-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/0g-labs/ai-preferences/0g-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/0g-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/0g-labs/data-license/0g-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/0g-labs-data-license.yml
created: '2026-08-05'
description: '0G Labs builds 0G (Zero Gravity), a decentralized AI operating system (deAIOS) that packages four modular layers into one stack: 0G Chain, an EVM-compatible Layer 1 with sub-second finality (mainnet "Aristotle", chain ID 16661); 0G Storage, a decentralized storage network for large AI datasets addressed by Merkle root hash and reachable through an indexer service, Go/TypeScript SDKs and a CLI; 0G DA, a data-availability layer using erasure coding and KZG commitments that OP Stack, Arbitrum Nitro and AVS rollups can settle against; and the 0G Compute Network, a decentralized GPU marketplace where every inference provider runs inside a TEE and attests to the model it serves. The developer-facing API is the 0G Compute Router at router-api.0g.ai — an OpenAI- and Anthropic-compatible gateway in front of the whole provider network, with a published OpenAPI 3.0 covering chat completions, the Anthropic messages shape, image generation and edits (sync and async), audio transcription,
  video generation, model and provider catalogs, routing preview, account balance and usage, and API-key management. Authentication splits into billable `sk-` API keys for inference and scope-limited `mk-` management keys for account and key administration.'
image: https://cdn.prod.website-files.com/680b884d38733122a923739b/68269581b10a2233094e3208_Group%201171275720.webp
layout: provider
modified: '2026-10-06'
name: 0G Labs
nav: Providers
network: true
overview: '0G Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, API Key API, Inference API, and 6 more. Tagged areas include Artificial Intelligence, Inference, LLM, GPU Compute, and Decentralized Compute.


  The 0G Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  0G Labs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 43 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 0
  name: 0G Labs Rate Limits
  slug: 0g-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: 0G Labs API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 6
  slug: 0g-labs-rules
score:
  band: developing
  composite: 52.1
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
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 38
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 54.5
    developer_ergonomics: 81.4
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 52.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: first-party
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
screenshot: https://apis.io/screenshots/0g-labs/0g-labs-2026-08-07T160641.png
security:
- kind: authentication
  name: 0G Labs Authentication
  slug: 0g-labs-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: 0G Labs Domain Security
  slug: 0g-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 0g-labs
tags:
- Artificial Intelligence
- Inference
- LLM
- GPU Compute
- Decentralized Compute
- Blockchain
- Web3
- EVM
- Decentralized Storage
- Data Availability
- OpenAI-Compatible
- Trusted Execution Environment
- Agent-Native
- Crypto Infrastructure
website: https://0g.ai
---
