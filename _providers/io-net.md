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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: OpenAI-compatible inference API for open-source AI models hosted on io.net's decentralized GPU network. Exposes /v1/models and /v1/chat/completions over the base URL https://api.intelligence.io.soluti
  name: IO Intelligence API
  slug: io-intelligence-api
- description: REST API for discovering, configuring, and running AI agents and agentic workflows on io.net's no-code workflow editor. Supports agent discovery, workflow execution, workflow-schema retrieval, and CRU
  name: IO Agents API
  slug: io-agents-api
- description: Container-as-a-Service REST API for deploying GPU-backed containers across io.net's decentralized network. Operations include container deployment and termination, real-time log streaming, replica ava
  name: IO Cloud Container-as-a-Service API
  slug: io-cloud-caas-api
- description: VM-as-a-Service REST API for provisioning, extending, and terminating GPU virtual machines on io.net. Surfaces hardware availability and pricing, supports multi-VM cluster orchestration, and exposes j
  name: IO Cloud VM-as-a-Service API
  slug: io-cloud-vmaas-api
- description: 'Network analytics API exposing device summaries and detailed metrics, block-reward analysis, proof-of-work challenge tracking, and device notifications. Powers the public IO Explorer dashboard and is '
  name: IO Explorer API
  slug: io-explorer-api
- description: Administrative API for creating scoped sub-API keys with per-model restrictions and per-key credit limits, tracking usage and aggregated spend, and revoking keys. Designed for teams and partners resel
  name: IO Sub-API Key Management API
  slug: io-sub-api-key-api
- description: Hosted Model Context Protocol server at https://mcp.io.solutions/mcp that exposes IO Cloud provisioning and management tools to MCP-aware agents (Claude Desktop, Claude Code, Cursor, etc.). Authentica
  name: IO Cloud MCP Server
  slug: io-cloud-mcp-server
- description: Open-source FastAPI remote attestation service for Intel TDX and NVIDIA H200 confidential VMs operating on the io.net network. Issues verifiable cryptographic attestations that a workload is running i
  name: Confidential Compute Attestation Agent API
  slug: cc-attestation-agent-api
- baseURL: https://api.io.solutions
  baseurl_source: declared
  description: io.net guides API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: io.net guides API
  slug: guides-api
- baseURL: https://api.io.solutions
  baseurl_source: declared
  description: io.net reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: io.net reference API
  slug: reference-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/io-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/io-net/mcp/io-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/io-net-mcp.yml
- group: design
  href: https://artifacts.apis.io/io-net/rules/io-net-rules.yml
  title: ''
  type: Spectral
  url: rules/io-net-rules.yml
- group: design
  href: https://artifacts.apis.io/io-net/json-ld/io-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/io-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/io-net/vocabulary/io-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/io-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/io-net/data-model/io-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/io-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/io-net/authentication/io-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/io-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/io-net/conformance/io-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/io-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/io-net/llms/io-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/io-net-llms.txt
- group: other
  href: https://artifacts.apis.io/io-net/hosts/io-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/io-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/io-net/integrations/io-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/io-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/io-net/vendors/io-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/io-net-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.io.net/en/support/home
- group: start
  title: ''
  type: SignUp
  url: https://io.net/signup/cloud
- group: other
  title: ''
  type: Leadership
  url: https://io.net/team
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ionet-official/cc-attestation-agent-api/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/io-net/security/io-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/io-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://io.net
- group: start
  title: ''
  type: Portal
  url: https://io.net
- group: docs
  title: ''
  type: Documentation
  url: https://io.net/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.io.net
- group: start
  title: ''
  type: GettingStarted
  url: https://io.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://io.net/docs/reference/ai-models/get-started-with-io-intelligence-api
- group: other
  title: ''
  type: Intelligence
  url: https://io.net/intelligence
- group: other
  title: ''
  type: Cloud
  url: https://io.net/cloud
- group: other
  title: ''
  type: Explorer
  url: https://explorer.io.net
- group: start
  title: ''
  type: Signup
  url: https://ai.io.net
- group: start
  title: ''
  type: Console
  url: https://ai.io.net
- group: auth
  title: ''
  type: APIKeys
  url: https://ai.io.net/ai/api-keys
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ionet-official
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ionet-official/io-net-official-setup-script
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ionet-official/io_launch_binaries
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ionet-official/io-ray-serve-chat-demo
- group: company
  title: ''
  type: Blog
  url: https://io.net/blog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ionet
- group: other
  title: ''
  type: Medium
  url: https://ionet.medium.com
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ionet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://io.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://io.net/privacy
- group: commercial
  href: https://artifacts.apis.io/io-net/terms/io-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/io-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/io-net/privacy/io-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/io-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/io-net/eligibility/io-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/io-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/io-net/ai-preferences/io-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/io-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/io-net/data-license/io-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/io-net-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Documentation is served via Mintlify and renders HTML/JS without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://io.net/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: 'io.net is a decentralized GPU network for AI compute, built on Solana, that aggregates idle consumer and data-center GPUs (NVIDIA A100, H100, H200, and Blackwell-class) into on-demand, geo-distributed compute clusters orchestrated with the Ray framework. The platform exposes a Web3-native alternative to hyperscaler GPU cloud through several developer-facing surfaces: IO Intelligence (an OpenAI-compatible inference API for 15+ open-source models including Llama 3.3 70B), IO Cloud (Container-as-a-Service and VM-as-a-Service APIs for deploying GPU containers, Ray clusters, Kubernetes clusters, and bare-metal instances), IO Agents (agent and agentic-workflow APIs), IO Explorer (a network analytics API for devices, clusters, and block rewards), IO Worker (the supplier-side onboarding stack), IO ID (the account/wallet hub), and IO Staking. Confidential Compute on Intel TDX-enabled H100/H200/B200 GPUs and a remote attestation service for Intel TDX and NVIDIA H200 confidential VMs
  round out the security surface. The IO token is an SPL token on Solana used for settlement, staking, and rewards; fiat and USDC payments are accepted and converted to IO. io.net also publishes an MCP server at mcp.io.solutions for agent-driven cluster provisioning. The platform''s tagline is "the open-source AI infrastructure platform" and its commercial pitch is AI compute at 50–70% below comparable hyperscaler rates.'
features:
- IO Intelligence — OpenAI-compatible inference API for 15+ open-source models including Llama 3.3 70B
- IO Cloud — decentralized GPU compute spanning Container-as-a-Service, Ray clusters, Kubernetes clusters, and bare-metal
- IO Agents — agentic workflow builder with no-code visual editor and Agents API
- IO Explorer — network analytics, device and cluster metrics, block-reward tracking, proof-of-work transparency
- IO Worker — supplier-side onboarding for GPU providers across Ubuntu, Windows, macOS, HiveOS
- IO ID — unified user dashboard for wallets, credits, usage, and withdrawals
- IO Staking — device-owner staking plus collaborative co-staking with reliability scoring
- Confidential Compute on Intel TDX-enabled H100/H200/B200 GPUs with remote attestation
- Confidential Inference with cryptographic proof of secure execution
- MCP server at mcp.io.solutions for agent-driven IO Cloud provisioning
- Built on Solana — IO is an SPL token; fiat and USDC payments accepted and converted to IO
- Ray framework orchestration for distributed AI workloads
- Sub-API keys with per-model restrictions and per-key credit limits
- Vision (image upload) and reasoning content supported on IO Intelligence
- OpenAI SDK drop-in compatibility (`openai` Python / Node) with custom base_url
- Stripe / fiat credit-card billing alongside crypto settlement
- Pitched at 50–70% below hyperscaler GPU pricing
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/io-net.png
json_schemas:
- name: GetApiV1ModelsResponse
  property_count: 1
  slug: io-net-get-api-v1-models-response
- name: GetApiV1ResponsesResponse
  property_count: 25
  slug: io-net-get-api-v1-responses-response
- name: GetV1ApiKeysSubKeysResponse
  property_count: 2
  slug: io-net-get-v1-api-keys-sub-keys-response
- name: GetV1ModelsResponse
  property_count: 1
  slug: io-net-get-v1-models-response
- name: PostApiV1ChatCompletionsResponse
  property_count: 1
  slug: io-net-post-api-v1-chat-completions-response
- name: PostApiV1ResponsesResponse
  property_count: 4
  slug: io-net-post-api-v1-responses-response
- name: PostV1ApiKeysSubKeysResponse
  property_count: 2
  slug: io-net-post-v1-api-keys-sub-keys-response
- name: PostV1PrivateAttestationRequest
  property_count: 2
  slug: io-net-post-v1-private-attestation-request
- name: PostV1PrivateAttestationResponse
  property_count: 5
  slug: io-net-post-v1-private-attestation-response
- name: PostV1PrivateCompletionsRequest
  property_count: 3
  slug: io-net-post-v1-private-completions-request
jsonld:
- class_count: 11
  name: Io Net Context
  property_count: 39
  slug: io-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.io.solutions.
  name: io.net MCP Server
  slug: io-net-mcp-yml
modified: '2026-05-25'
name: io.net
nav: Providers
network: true
overview: 'io.net is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including guides API, reference API, and 8 more. Tagged areas include Artificial Intelligence, GPU, Decentralized Compute, DePIN, and Web3.


  The io.net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  io.net''s developer surface includes authentication, support, signup flow, developer portal, documentation, getting-started guide, API reference, and 37 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: io.net API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: io-net-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: base
      contribution: 6.22
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 37.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 57.6
    discoverability: 73.3
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/io-net/io-net-2026-06-20T183527.png
security:
- kind: authentication
  name: io.net Authentication
  slug: io-net-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: io.net Domain Security
  slug: io-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: io-net-agent-skill-api-keys-manage-sub-keys
  slug: io-net-agent-skill-api-keys-manage-sub-keys
  url: https://artifacts.apis.io/io-net/skills/io-net-agent-skill-api-keys-manage-sub-keys.md
slug: io-net
tags:
- Artificial Intelligence
- GPU
- Decentralized Compute
- DePIN
- Web3
- Solana
- Inference
- LLM
- Distributed Computing
- Ray
- Kubernetes
- Containers
- Confidential Compute
- Agents
- MCP
website: https://io.net
---
