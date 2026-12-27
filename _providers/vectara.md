---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Vectara Agentic Access
  operation_count: 34
  slug: vectara-agentic-access
  summary_line: 34 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Multi-turn conversational interface over a Vectara corpus that maintains chat history and produces grounded, cited answers with optional streaming.
  name: Vectara Chat API
  slug: vectara-chat-api
- description: OAuth 2.0 client credentials flow used to obtain a short-lived JWT for calling the Vectara REST API.
  name: Vectara OAuth 2.0 Token API
  slug: vectara-oauth2-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: Build and operate agents over Vectara corpora.
  name: Vectara Agents API
  phrasing_intents:
  - id: listAgents
    intent: List my agents
    question: Which agents have I created in Vectara?
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent with instructions?
  - id: getAgent
    intent: Get an agent
    question: What instructions and tools does a particular agent have?
  - id: updateAgent
    intent: Update an agent
    question: Can I change the instructions of an existing agent?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I delete an agent I no longer use?
  - id: listAgentSessions
    intent: List an agent's sessions
    question: What conversation sessions have been run with an agent?
  - id: createAgentSession
    intent: Start a conversation session with an agent
    question: How do I start a new chat session with an agent?
  - id: addAgentTurn
    intent: Send a message to an agent session
    question: How do I send a question to an agent in a session?
  phrasing_ops: 8
  slug: vectara-agents-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: OAuth 2.0 client credentials flow for obtaining JWT tokens.
  name: Vectara Authentication API
  phrasing_intents:
  - id: getOauthToken
    intent: Get an OAuth access token
    question: How do I get an access token for the Vectara API?
  phrasing_ops: 1
  slug: vectara-authentication-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: Create, list, update, and delete corpora that hold indexed documents.
  name: Vectara Corpora API
  phrasing_intents:
  - id: listCorpora
    intent: List corpora
    question: Which corpora do I have in Vectara?
  - id: createCorpus
    intent: Create a corpus
    question: How do I create a new corpus for my documents?
  - id: getCorpus
    intent: Get a corpus's metadata
    question: What are the settings of a particular corpus?
  - id: updateCorpus
    intent: Update a corpus
    question: How do I rename an existing corpus?
  - id: deleteCorpus
    intent: Delete a corpus
    question: How do I delete a corpus I no longer need?
  - id: resetCorpus
    intent: Reset a corpus
    question: How do I clear all documents out of a corpus but keep the corpus?
  - id: computeCorpusSize
    intent: Compute a corpus's size
    question: How many documents does a corpus hold?
  phrasing_ops: 7
  slug: vectara-corpora-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: Upload, index, retrieve, update, and delete documents in a corpus.
  name: Vectara Documents API
  phrasing_intents:
  - id: uploadFile
    intent: Upload an unstructured file to a corpus
    question: How do I upload a PDF or DOCX file so it gets parsed and indexed?
  - id: listDocuments
    intent: List documents in a corpus
    question: Which documents are in my Vectara corpus?
  - id: addDocument
    intent: Add a structured document to a corpus
    question: How do I add a structured document with parts and metadata to a corpus?
  - id: bulkDeleteDocuments
    intent: Delete corpus documents by metadata filter
    question: How do I remove all documents in a corpus that match a metadata filter?
  - id: getDocument
    intent: Retrieve a document from a corpus
    question: How do I fetch a document by its ID from a corpus?
  - id: updateDocument
    intent: Update a document's metadata
    question: How do I change the metadata on an existing corpus document?
  - id: deleteDocument
    intent: Delete a document from a corpus
    question: How do I remove one document from a corpus by its ID?
  - id: summarizeDocument
    intent: Summarize a document in a corpus
    question: How do I get a LLM-generated summary of a corpus document?
  phrasing_ops: 8
  slug: vectara-documents-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: Manage pipelines and inspect pipeline runs.
  name: Vectara Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List pipelines
    question: Which pipelines are available in my account?
  - id: createPipeline
    intent: Create a pipeline
    question: How do I create a new pipeline?
  - id: listPipelineRuns
    intent: List pipeline runs
    question: Which runs have been executed on my pipelines?
  phrasing_ops: 3
  slug: vectara-pipelines-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: Semantic, keyword, and hybrid queries with optional grounded generation.
  name: Vectara Query API
  phrasing_intents:
  - id: queryCorpus
    intent: Ask a question over a corpus
    question: How do I ask a question over a single Vectara corpus?
  - id: searchCorpus
    intent: Search documents in a corpus
    question: How do I search documents in a corpus without a generation answer?
  - id: queriesCorpus
    intent: Run a multi-stage query over a corpus
    question: How do I run a multi-stage query over a corpus?
  phrasing_ops: 3
  slug: vectara-query-api
- baseURL: https://api.vectara.io/v2
  baseurl_source: declared
  description: Manage tools and tool servers used by agents.
  name: Vectara Tools API
  phrasing_intents:
  - id: listTools
    intent: List tools
    question: Which tools are available for my agents to use?
  - id: createTool
    intent: Create a tool
    question: How do I add a new tool for my agents to use?
  - id: listToolServers
    intent: List tool servers
    question: Which tool servers are registered?
  - id: createToolServer
    intent: Register a custom tool server
    question: How do I register a custom tool server so my agents can call it?
  phrasing_ops: 4
  slug: vectara-tools-api
artifact_total: 45
collections:
- collection_type: postman
  name: Vectara REST Agents API
  slug: postman-vectara-agents-api
- collection_type: postman
  name: Vectara REST Agents Authentication API
  slug: postman-vectara-authentication-api
- collection_type: postman
  name: Vectara REST Agents Corpora API
  slug: postman-vectara-corpora-api
- collection_type: postman
  name: Vectara REST Agents Documents API
  slug: postman-vectara-documents-api
- collection_type: postman
  name: Vectara REST Agents Pipelines API
  slug: postman-vectara-pipelines-api
- collection_type: postman
  name: Vectara REST Agents Query API
  slug: postman-vectara-query-api
- collection_type: postman
  name: Vectara REST Agents Tools API
  slug: postman-vectara-tools-api
- collection_type: open
  name: Vectara REST Agents API
  slug: open-vectara-agents-api
- collection_type: open
  name: Vectara REST Agents Authentication API
  slug: open-vectara-authentication-api
- collection_type: open
  name: Vectara REST Agents Corpora API
  slug: open-vectara-corpora-api
- collection_type: open
  name: Vectara REST Agents Documents API
  slug: open-vectara-documents-api
- collection_type: open
  name: Vectara REST Agents Pipelines API
  slug: open-vectara-pipelines-api
- collection_type: open
  name: Vectara REST Agents Query API
  slug: open-vectara-query-api
- collection_type: open
  name: Vectara REST Agents Tools API
  slug: open-vectara-tools-api
- collection_type: open
  name: Vectara REST API
  slug: open-vectara
common:
- group: other
  href: https://artifacts.apis.io/vectara/capabilities/vectara-capability-edges.yml
  title: Vectara Business Capability Map
  type: CapabilityMap
  url: capabilities/vectara-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vectara/overview
- group: agent
  href: https://artifacts.apis.io/vectara/agentic-access/vectara-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vectara-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vectara/security/vectara-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vectara-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vectara/security/vectara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vectara-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vectara/authentication/vectara-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vectara-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vectara/scopes/vectara-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vectara-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.vectara.com/
- group: other
  title: ''
  type: Developer
  url: https://docs.vectara.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vectara.com/docs/rest-api/
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.vectara.com/vectara-oas-v2.yaml
- group: build
  title: Vectara Python SDK
  type: SDKs
  url: https://github.com/vectara/python-sdk
- group: build
  title: Vectara TypeScript SDK
  type: SDKs
  url: https://github.com/vectara/typescript-sdk
- group: build
  title: Vectara Agentic (Python)
  type: SDKs
  url: https://github.com/vectara/py-vectara-agentic
- group: build
  title: LangChain Vectara
  type: SDKs
  url: https://github.com/vectara/langchain-vectara
- group: build
  title: Vectara MCP Server
  type: Tools
  url: https://github.com/vectara/vectara-mcp
- group: build
  title: Vectara Ingest
  type: Tools
  url: https://github.com/vectara/vectara-ingest
- group: build
  title: Vectara UI
  type: Tools
  url: https://github.com/vectara/vectara-ui
- group: build
  title: React Search Widget
  type: Tools
  url: https://github.com/vectara/react-search
- group: build
  title: React Chatbot Widget
  type: Tools
  url: https://github.com/vectara/react-chatbot
- group: build
  title: Stream Query Client
  type: Tools
  url: https://github.com/vectara/stream-query-client
- group: build
  title: Create UI Generator
  type: Tools
  url: https://github.com/vectara/create-ui
- group: build
  title: Vectara Answer Reference App
  type: Tools
  url: https://github.com/vectara/vectara-answer
- group: build
  title: Open RAG Evaluation
  type: Tools
  url: https://github.com/vectara/open-rag-eval
- group: build
  title: Hallucination Leaderboard (HHEM)
  type: Tools
  url: https://github.com/vectara/hallucination-leaderboard
- group: build
  title: Vectara Agent Skills
  type: Tools
  url: https://github.com/vectara/agent-skills
- group: build
  title: Getting Started Examples
  type: Examples
  url: https://github.com/vectara/getting-started
- group: build
  title: Example Notebooks
  type: Examples
  url: https://github.com/vectara/example-notebooks
- group: build
  title: Design Patterns
  type: Examples
  url: https://github.com/vectara/design-patterns
- group: build
  title: ''
  type: GitHub
  url: https://github.com/vectara
- group: company
  title: ''
  type: Blog
  url: https://www.vectara.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vectara.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vectara.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.vectara.com/docs/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vectara.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vectara.com/legal/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vectara/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.vectara.com/docs/release-notes
- group: build
  title: ''
  type: Integrations
  url: https://docs.vectara.com/docs/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.vectara.com/llms.txt
- group: operate
  href: https://artifacts.apis.io/vectara/rate-limits/vectara-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vectara-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vectara/plans/vectara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vectara-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/vectara/finops/vectara-finops.yml
  title: ''
  type: FinOps
  url: finops/vectara-finops.yml
- group: design
  href: https://artifacts.apis.io/vectara/rules/vectara-rules.yml
  title: ''
  type: Rules
  url: rules/vectara-rules.yml
- group: design
  href: https://artifacts.apis.io/vectara/vocabulary/vectara-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vectara-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/vectara/terms/vectara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vectara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vectara/privacy/vectara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vectara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vectara/eligibility/vectara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vectara-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vectara/data-license/vectara-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vectara-data-license.yml
created: '2026-05-23'
description: Vectara is a Retrieval Augmented Generation (RAG) as a service platform that provides grounded generative AI for enterprises. The API-first platform exposes a unified REST API v2 for managing corpora, ingesting documents, performing semantic and hybrid search, generating answers with hallucination detection via the Hughes Hallucination Evaluation Model (HHEM), and building agents and pipelines on top of enterprise data. Headquartered in Mountain View, California and founded by former Google Search engineers, Vectara ships first-party Python and TypeScript SDKs, a public MCP server, React UI widgets, and an open ingestion framework.
examples:
- key_count: 2
  name: Vectara Add Document Example
  slug: vectara-add-document-example
- key_count: 2
  name: Vectara Create Corpus Example
  slug: vectara-create-corpus-example
- key_count: 2
  name: Vectara Oauth Token Example
  slug: vectara-oauth-token-example
- key_count: 2
  name: Vectara Query Corpus Example
  slug: vectara-query-corpus-example
finops:
- has_sources: true
  method: derived
  name: Vectara Finops
  primary_unit: 1 saas deployment
  service_category: ''
  slug: vectara-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vectara.png
json_schemas:
- name: Vectara Agent
  property_count: 8
  slug: vectara-agent
- name: Vectara Corpus
  property_count: 10
  slug: vectara-corpus
- name: Vectara Document
  property_count: 4
  slug: vectara-document
- name: Vectara Query Request
  property_count: 4
  slug: vectara-query
json_structures:
- name: Vectara Corpus Structure
  property_count: 0
  slug: vectara-corpus-structure
jsonld:
- class_count: 22
  name: Vectara Context
  property_count: 4
  slug: vectara-context
layout: provider
modified: '2026-05-25'
name: Vectara
nav: Providers
network: true
overview: 'Vectara publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Authentication API, Corpora API, and 6 more. Tagged areas include Artificial Intelligence, Agents, Corpora, Embeddings, and Enterprise Search.


  The Vectara catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vectara''s developer surface includes authentication, documentation, tooling, code examples, GitHub presence, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: Vectara Plans Pricing
  plan_count: 4
  slug: vectara-plans-pricing
- name: Vectara Price Estimates
  plan_count: 0
  slug: vectara-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: Vectara Rate Limits
  slug: vectara-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vectara — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vectara-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Vectara API Rules
  rule_count: 4
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: vectara-rules
scopes:
- name: Vectara Scopes
  scope_count: 0
  slug: vectara-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 17.9
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 27.3
    contract_quality: 68.9
    developer_ergonomics: 40.7
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vectara/vectara-2026-06-20T200838.png
security:
- kind: authentication
  name: Vectara Authentication
  slug: vectara-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Vectara Domain Security
  slug: vectara-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vectara Trust Center
  slug: vectara-trust-center
  summary_line: SOC 2, ISO 27001
slug: vectara
tags:
- Artificial Intelligence
- Agents
- Corpora
- Embeddings
- Enterprise Search
- Generative AI
- Grounded Generation
- Hallucination Detection
- LLM
- MCP
- RAG
- Retrieval
- Search
- Semantic Search
- Vector Search
website: https://www.vectara.com/
---
