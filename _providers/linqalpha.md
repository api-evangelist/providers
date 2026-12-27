---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Briefing Agent — automated market briefings with scheduling and delivery
  name: LinqAlpha Briefing API
  phrasing_intents:
  - id: briefingSse
    intent: Stream a briefing from a prompt
    question: Can I stream a briefing back as it's generated, not wait for the full result?
  - id: briefingPreview
    intent: Preview a briefing as a fire-and-forget job
    question: Can I queue a briefing and check back later for the result instead of waiting?
  - id: briefingRun
    intent: Run an existing briefing by ID
    question: Can I re-run one of my saved briefings on demand?
  - id: listBriefings
    intent: List my scheduled briefings
    question: Which briefings do I have scheduled?
  - id: createBriefing
    intent: Create a scheduled briefing
    question: How do I create a briefing that runs automatically every day?
  - id: updateBriefing
    intent: Update a briefing
    question: Can I change the topic or schedule of an existing briefing?
  - id: deleteBriefing
    intent: Delete a briefing
    question: Can I delete a briefing schedule I no longer need?
  - id: listBriefingDeliveries
    intent: List a briefing's delivery history
    question: When was my briefing delivered in the past?
  phrasing_ops: 10
  slug: linqalpha-briefing-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Customer Connectors — customer-owned MCP connector management
  name: LinqAlpha Connectors API
  phrasing_intents:
  - id: getV2Connectors
    intent: List customer connectors
    question: Which data connectors are set up for my organization?
  - id: postV2Connectors
    intent: Create a customer connector
    question: How do I add a new data connector for my organization?
  - id: getV2ConnectorsById
    intent: Get a customer connector
    question: What metadata is stored for one of my connectors?
  - id: patchV2ConnectorsById
    intent: Update a customer connector
    question: Can I rename an existing connector?
  - id: deleteV2ConnectorsById
    intent: Delete a customer connector
    question: How do I remove a data connector from my organization?
  - id: postV2ConnectorsByIdTest
    intent: Test a customer connector
    question: How do I check that a connector is working?
  phrasing_ops: 6
  slug: linqalpha-connectors-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Data retrieval and mapping
  name: LinqAlpha Data API
  phrasing_intents:
  - id: getV1ChatMessagesByChatMessageId
    intent: Get a chat message by ID
    question: How do I fetch a single chat message from the LinqAlpha chat API?
  - id: getV1References
    intent: Get the evidence references behind a chat message
    question: Which source documents did the LinqAlpha model cite in a chat message?
  - id: getV2ConversationsByConversationIdReferences
    intent: Get citations used in a conversation
    question: Which citations did the model use in a conversation?
  - id: getV2AnalyticsConversationsByConversationIdReferences
    intent: Get enriched citations for an analytics conversation
    question: Can I get the citations from an analytics conversation in normalized format with enriched metadata?
  - id: postV1Ttsql
    intent: Convert a natural language question to SQL
    question: How do I turn a plain-English question into SQL that I can run?
  - id: getV1MapTickers
    intent: Map ticker symbols to stock IDs
    question: How do I get the Bloomberg stock ID for a ticker like AAPL?
  - id: getV1DocumentsByDocumentIdPresignedUrl
    intent: Get a presigned URL for a document
    question: How do I download the original document file behind a reference?
  - id: getV1DocumentsBatchPresignedUrls
    intent: Get presigned URLs for many documents
    question: Can I download several source documents in one request?
  phrasing_ops: 10
  slug: linqalpha-data-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Conversation feedback
  name: LinqAlpha Feedback API
  phrasing_intents:
  - id: postV1ConversationsByConversationIdFeedback
    intent: Rate a conversation's AI responses
    question: Can I tell Linq whether an AI response was helpful or not?
  - id: deleteV1ConversationsByConversationIdFeedback
    intent: Remove feedback on a conversation
    question: Can I delete my feedback on a conversation?
  phrasing_ops: 2
  slug: linqalpha-feedback-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: LinqAlpha MCP — Financial data tools for AI assistants via Model Context Protocol
  name: LinqAlpha MCP API
  phrasing_intents:
  - id: postV1Mcp
    intent: Query financial data through MCP
    question: How does an AI assistant get company fundamentals and earnings estimates over MCP?
  phrasing_ops: 1
  slug: linqalpha-mcp-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Research Management System
  name: LinqAlpha RMS API
  phrasing_intents:
  - id: postV1Organizations
    intent: Create an organization
    question: How do I create a new organization in LinqAlpha?
  - id: postV1RmsChat
    intent: Chat with the Research Management System
    question: How do I ask a streaming research question through the RMS chat?
  - id: postV1RmsDeepResearch
    intent: Run a deep research search
    question: Can I run a deep research search that pulls from specific documents or stock IDs?
  - id: postV1StopStream
    intent: Pause an RMS chat stream
    question: How do I pause a streaming RMS chat I started?
  phrasing_ops: 4
  slug: linqalpha-rms-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Search and generate responses
  name: LinqAlpha Search API
  phrasing_intents:
  - id: postV2AnalyticsMessagesByChatMessageIdJudge
    intent: Judge an Analytics answer's source grounding
    question: How do I check whether an Analytics answer is supported by its cited sources?
  - id: postV1Search
    intent: Search documents without generating a response
    question: Can I search only the documents Linq found for a query, without a generated answer?
  - id: postV2ChatSse
    intent: Generate a chat answer with search results
    question: How do I get a generated answer to a question with its search results streamed?
  - id: postV1AnalyticsSse
    intent: Generate an agentic analytics answer
    question: Can I get a multi-step analytics answer with reasoning and tool calls?
  - id: postV2AnalyticsSse
    intent: Generate an agentic analytics answer with filters
    question: Can I choose which document sources an analytics answer uses?
  phrasing_ops: 5
  slug: linqalpha-search-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Source batch and file management
  name: LinqAlpha Source Management API
  phrasing_intents:
  - id: postV1SourceBatches
    intent: Create a batch for document sources
    question: How do I group several documents into one source batch?
  - id: postV1SourcesUploadUrl
    intent: Get a presigned URL to upload a file
    question: How do I upload a file to a source batch without staging it?
  - id: postV1Sources
    intent: Register an uploaded file as a source
    question: How do I register a file that's already in S3 as a source?
  - id: getV1SourcesBySourceId
    intent: Check a source's processing status
    question: Is my uploaded document ready to search yet?
  phrasing_ops: 4
  slug: linqalpha-source-management-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: Sync status — check organization, document, and container sync progress
  name: LinqAlpha Status API
  phrasing_intents:
  - id: getV1StatusSync
    intent: Check the organization's sync status
    question: How many searchable-aware documents does my organization have, and what is the sync status?
  - id: getV1StatusDocuments
    intent: Check per-document sync status
    question: Which documents in my organization are still syncing?
  - id: getV1StatusContainers
    intent: Check per-container sync status
    question: What is the sync status of each container and its children?
  phrasing_ops: 3
  slug: linqalpha-status-api
- baseURL: https://api.linqalpha.com
  baseurl_source: declared
  description: The Vault API from LinqAlpha — 3 operation(s) for vault.
  name: LinqAlpha Vault API
  phrasing_intents:
  - id: postV2VaultPresignedUrl
    intent: Get a presigned upload URL for Vault
    question: How do I upload a file into Vault before confirming it?
  - id: postV2VaultConfirm
    intent: Confirm a Vault file upload
    question: How do I register a file I already uploaded to Vault?
  - id: getV2VaultStatus
    intent: Check Vault document processing status
    question: Has my Vault document finished processing?
  phrasing_ops: 3
  slug: linqalpha-vault-api
artifact_total: 30
collections:
- collection_type: open
  name: LinqAlpha Briefing API
  slug: open-linqalpha-briefing-api
- collection_type: open
  name: LinqAlpha Briefing Connectors API
  slug: open-linqalpha-connectors-api
- collection_type: open
  name: LinqAlpha Briefing Data API
  slug: open-linqalpha-data-api
- collection_type: open
  name: LinqAlpha Briefing Feedback API
  slug: open-linqalpha-feedback-api
- collection_type: open
  name: LinqAlpha Briefing MCP API
  slug: open-linqalpha-mcp-api
- collection_type: open
  name: LinqAlpha Briefing RMS API
  slug: open-linqalpha-rms-api
- collection_type: open
  name: LinqAlpha Briefing Search API
  slug: open-linqalpha-search-api
- collection_type: open
  name: LinqAlpha Briefing Source Management API
  slug: open-linqalpha-source-management-api
- collection_type: open
  name: LinqAlpha Briefing Status API
  slug: open-linqalpha-status-api
- collection_type: open
  name: LinqAlpha Briefing Vault API
  slug: open-linqalpha-vault-api
common:
- group: company
  title: ''
  type: Website
  url: https://linqalpha.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://linqalpha.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linqalpha.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.linqalpha.com/api-reference/basic/analytics-sse
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linqalpha.com/quickstart
- group: docs
  href: https://artifacts.apis.io/linqalpha/openapi/_original/linqalpha-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/linqalpha-openapi-original.json
- group: company
  title: ''
  type: Blog
  url: https://linqalpha.com/blog
- group: operate
  title: ''
  type: Support
  url: https://linqalpha.com/contact-sales
- group: start
  title: ''
  type: SignUp
  url: https://chat.linqalpha.com/analytics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linqalpha.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linqalpha.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/linqalpha/mcp/linqalpha-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linqalpha-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linqalpha/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/linqalpha/llms/linqalpha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linqalpha-llms.txt
- group: auth
  href: https://artifacts.apis.io/linqalpha/authentication/linqalpha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linqalpha-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linqalpha/scopes/linqalpha-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linqalpha-scopes.yml
- group: design
  href: https://artifacts.apis.io/linqalpha/conventions/linqalpha-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linqalpha-conventions.yml
- group: design
  href: https://artifacts.apis.io/linqalpha/errors/linqalpha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linqalpha-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/linqalpha/rate-limits/linqalpha-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linqalpha-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/linqalpha/lifecycle/linqalpha-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linqalpha-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linqalpha.com/
- group: design
  href: https://artifacts.apis.io/linqalpha/conformance/linqalpha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linqalpha-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://linqalpha.com/security
- group: auth
  href: https://artifacts.apis.io/linqalpha/security/linqalpha-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linqalpha-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linqalpha/security/linqalpha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linqalpha-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/linqalpha/well-known/linqalpha-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linqalpha-well-known.yml
- group: design
  href: https://artifacts.apis.io/linqalpha/data-model/linqalpha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linqalpha-data-model.yml
- group: other
  href: https://artifacts.apis.io/linqalpha/overlays/linqalpha-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/linqalpha-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/linqalpha/terms/linqalpha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linqalpha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linqalpha/privacy/linqalpha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linqalpha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linqalpha/compliance/linqalpha-compliance.yml
  title: ''
  type: Attestations
  url: compliance/linqalpha-compliance.yml
- group: docs
  href: https://artifacts.apis.io/linqalpha/ai-preferences/linqalpha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linqalpha-ai-preferences.yml
created: '2026-07-17'
description: LinqAlpha is a domain-specialized multi-agent AI platform for institutional investment research, serving hedge funds, asset managers and investment banks. It runs retrieval-augmented, agentic analysis across SEC filings, earnings-call transcripts, IR materials, news and macroeconomic data covering 57,600+ companies in 120+ countries and 30+ languages, returning answers with inline citations that resolve to the exact source chunks. The LinqAlpha API exposes that engine over a REST surface at api.linqalpha.com — streaming analytics and chat over Server-Sent Events, document search, natural-language-to-SQL, scheduled research briefings, an RMS/Vault ingestion path for a firm's own internal documents, and a source-grounding judge that scores how well each claim in an answer is backed by the sources it cited. LinqAlpha also publishes a first-party remote MCP server exposing 22 financial-data tools to AI assistants.
image: https://framerusercontent.com/assets/D0IBswEXPvcSQAQJ7aO65K0eLAA.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.linqalpha.com over HTTP.
  name: LinqAlpha MCP Server
  slug: linqalpha
modified: '2026-07-19'
name: LinqAlpha
nav: Providers
network: true
overview: 'LinqAlpha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Briefing API, Connectors API, Data API, and 7 more. Tagged areas include Company, Financial Services, Investment Research, Artificial Intelligence, and Agents.


  The LinqAlpha catalog on APIs.io includes 1 Spectral governance ruleset.


  LinqAlpha''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 25 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: LinqAlpha Rate Limits
  slug: linqalpha-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: LinqAlpha API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 11
  slug: linqalpha-rules
scopes:
- name: LinqAlpha Scopes
  scope_count: 1
  slug: linqalpha-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 20.6
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.77
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 56.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 50.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linqalpha/linqalpha-2026-07-25T225300.png
security:
- kind: authentication
  name: LinqAlpha Authentication
  slug: linqalpha-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: LinqAlpha Domain Security
  slug: linqalpha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LinqAlpha Trust Center
  slug: linqalpha-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, ISO 27001
skill_count: 3
skills:
- name: Run grounded LinqAlpha analytics and verify the citations
  slug: linqalpha-grounded-research
  url: https://artifacts.apis.io/linqalpha/skills/linqalpha-grounded-research.md
- name: Schedule and retrieve a LinqAlpha research briefing
  slug: linqalpha-scheduled-briefing
  url: https://artifacts.apis.io/linqalpha/skills/linqalpha-scheduled-briefing.md
- name: Upload internal documents to LinqAlpha and make them searchable
  slug: linqalpha-vault-ingestion
  url: https://artifacts.apis.io/linqalpha/skills/linqalpha-vault-ingestion.md
slug: linqalpha
tags:
- Company
- Financial Services
- Investment Research
- Artificial Intelligence
- Agents
- Market Data
- Stocks
- Economic Data
- SEC Filings
- RAG
- MCP
website: https://linqalpha.com/
---
