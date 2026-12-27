---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Contextual AI Agentic Access
  operation_count: 63
  slug: contextual-ai-agentic-access
  summary_line: 63 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Create, configure, and manage RAG agents.
  name: Contextual AI Agents API
  phrasing_intents:
  - id: list_agents_agents_get
    intent: List agents
    question: Which agents have I created?
  - id: create_agent_agents_post
    intent: Create an agent
    question: How do I create an agent that queries my datastores?
  - id: delete_agent_agents__agent_id__delete
    intent: Delete an agent
    question: How do I delete an agent?
  - id: edit_agent_agents__agent_id__put
    intent: Edit an agent
    question: How do I change the system prompt on an existing agent?
  - id: get_agent_metadata_agents__agent_id__metadata_get
    intent: Get an agent's metadata
    question: What configuration does a particular agent have?
  - id: reset_agent_agents__agent_id__reset_put
    intent: Reset an agent to defaults
    question: How do I restore an agent to its default configuration?
  - id: save_template_agents__agent_id__template_post
    intent: Save an agent as a template
    question: How do I save an agent's configuration as a reusable template?
  - id: list_templates_agents_templates_get
    intent: List agent templates
    question: What agent templates are available?
  phrasing_ops: 11
  slug: contextual-ai-agents-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Create and manage datastores that hold ingested knowledge.
  name: Contextual AI Datastores API
  phrasing_intents:
  - id: create_datastore_datastores_post
    intent: Create a datastore
    question: How do I create a new datastore for my agents?
  - id: list_datastores_datastores_get
    intent: List datastores
    question: Which datastores do I have access to?
  - id: reset_datastore_datastores__datastore_id__reset_put
    intent: Reset a datastore
    question: How do I wipe all documents out of a datastore?
  - id: edit_datastore_configuration_datastores__datastore_id__put
    intent: Rename or reconfigure a datastore
    question: Can I rename an existing datastore?
  - id: delete_datastore_datastores__datastore_id__delete
    intent: Delete a datastore
    question: How do I delete a datastore and all its documents?
  - id: get_datastore_metadata_datastores__datastore_id__metadata_get
    intent: Get a datastore's metadata
    question: Which agents use a given datastore?
  phrasing_ops: 6
  slug: contextual-ai-datastores-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Grounded generation with the Grounded Language Model (GLM).
  name: Contextual AI Generate API
  phrasing_intents:
  - id: generate_generate_post
    intent: Generate a grounded response from knowledge
    question: How do I get a faithful answer from the GLM that sticks to my knowledge sources?
  phrasing_ops: 1
  slug: contextual-ai-generate-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Evaluate model responses with natural-language unit tests.
  name: Contextual AI LMUnit API
  phrasing_intents:
  - id: lmunit_lmunit_post
    intent: Score a model response against a unit test
    question: How do I score a model's response against a unit test?
  phrasing_ops: 1
  slug: contextual-ai-lmunit-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Parse documents into structured, AI-ready markdown.
  name: Contextual AI Parse API
  phrasing_intents:
  - id: parse_parse_post
    intent: Parse a file into Markdown or JSON
    question: How do I turn a Word or PowerPoint file into structured Markdown?
  - id: parse_status_parse_jobs__job_id__status_get
    intent: Check a parse job's status
    question: Has my file parsing job finished?
  - id: parse_results_parse_jobs__job_id__results_get
    intent: Get the parsed output of a job
    question: Where do I download the Markdown or JSON output from a parse job?
  - id: parse_list_jobs_parse_jobs_get
    intent: List my parse jobs
    question: Which files have I uploaded for parsing recently?
  phrasing_ops: 4
  slug: contextual-ai-parse-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Instruction-following reranking of retrieved passages.
  name: Contextual AI Rerank API
  phrasing_intents:
  - id: rerank_rerank_post
    intent: Rerank documents by relevance to a query
    question: How do I rank a list of documents against a search query?
  phrasing_ops: 1
  slug: contextual-ai-rerank-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: Manage workspace users.
  name: Contextual AI Users API
  phrasing_intents:
  - id: get_users_users_get
    intent: List users in the tenant
    question: Who are the users in my tenant?
  - id: update_user_users_put
    intent: Update a user's roles or admin status
    question: How do I make a user a tenant admin?
  - id: remove_user_users_delete
    intent: Delete a user
    question: How do I remove a user from my tenant?
  - id: invite_users_users_post
    intent: Invite new users to the tenant
    question: How do I invite new people to my tenant?
  phrasing_ops: 4
  slug: contextual-ai-users-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: The /agents/{id}/query API from Contextual AI — 5 operation(s) for /agents/{id}/query.
  name: Contextual AI /agents/{id}/query API
  phrasing_intents:
  - id: Query_agents__agent_id__query_acl_post
    intent: Query an agent with an ACL path
    question: Can I query an agent through the /query/acl path and get its response?
  - id: Query_agents__agent_id__query_post
    intent: Query an agent
    question: How do I start a conversation with an agent and get its generated response?
  - id: Get_Retrieval_Info_agents__agent_id__query__message_id__retrieval_info_get
    intent: Get retrieval metadata for a message
    question: Which documents did an agent use to answer a particular message?
  - id: provide_feedback_agents__agent_id__feedback_post
    intent: Give feedback on an agent's generation or retrieval
    question: How do I rate an agent's answer or the documents it retrieved?
  - id: Get_Metrics_agents__agent_id__metrics_get
    intent: Get usage and feedback metrics for an agent
    question: How many queries has an agent handled and what feedback has it received?
  phrasing_ops: 5
  slug: contextual-ai-agents-id-query-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: The /billing API from Contextual AI — 7 operation(s) for /billing.
  name: Contextual AI /billing API
  phrasing_intents:
  - id: get_balance_billing_balance_get
    intent: Check my remaining credit balance
    question: How much credit is left on my account?
  - id: get_top_up_history_endpoint_billing_balance_top_ups_get
    intent: List my top-up history
    question: When did I last top up my account?
  - id: get_monthly_usage_endpoint_billing_usages_monthly_get
    intent: Get monthly usage for a tenant
    question: How much did I use last month?
  - id: get_acl_step_usage_endpoint_billing_usages_acl_get
    intent: Get Agent Composer step usage
    question: Which Agent Composer steps cost the most?
  - id: get_earliest_usage_date_endpoint_billing_usages_earliest_date_get
    intent: Find the earliest usage date
    question: When did my usage first start?
  - id: get_billing_mode_history_billing_billing_mode_history_get
    intent: Get billing mode history for a month
    question: Was my billing mode changed during a month?
  - id: get_billing_metadata_billing_metadata_get
    intent: Get billing metadata
    question: What billing mode is my tenant on?
  phrasing_ops: 7
  slug: contextual-ai-billing-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: The /contents API from Contextual AI — 2 operation(s) for /contents.
  name: Contextual AI /contents API
  phrasing_intents:
  - id: get_document_contents_datastores__datastore_id__contents_get
    intent: List content IDs in a datastore
    question: Which content IDs are stored in a datastore?
  - id: get_content_metadata_datastores__datastore_id__contents__content_id__metadata_get
    intent: Get metadata for a content item
    question: What metadata is stored for a content item?
  phrasing_ops: 2
  slug: contextual-ai-contents-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: The /datastores/{id}/documents API from Contextual AI — 5 operation(s) for /datastores/{id}/documents.
  name: Contextual AI /datastores/{id}/documents API
  phrasing_intents:
  - id: ingest_document_datastores__datastore_id__documents_post
    intent: Ingest a document into a datastore
    question: How do I upload a PDF into a datastore so it can be searched?
  - id: list_documents_datastores__datastore_id__documents_get
    intent: List documents in a datastore
    question: Which documents have been uploaded to a datastore?
  - id: get_document_metadata_datastores__datastore_id__documents__document_id__metadata_get
    intent: Get a document's metadata
    question: What is the status of a document's ingestion job?
  - id: update_document_metadata_datastores__datastore_id__documents__document_id__metadata_put
    intent: Update a document's metadata
    question: Can I add custom metadata to a document after it's ingested?
  - id: delete_document_datastores__datastore_id__documents__document_id__delete
    intent: Delete a document from a datastore
    question: How do I remove a document from a datastore permanently?
  - id: get_parse_results_datastores__datastore_id__documents__document_id__parse_get
    intent: Get parse results for a document
    question: What text did the system extract from an ingested document?
  - id: edit_chunk_content_datastores__datastore_id__chunks__content_id__content_put
    intent: Edit a chunk's text content
    question: Can I fix the text of a single chunk in a datastore?
  phrasing_ops: 7
  slug: contextual-ai-datastores-id-documents-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: The /extract API from Contextual AI — 9 operation(s) for /extract.
  name: Contextual AI /extract API
  phrasing_intents:
  - id: list_schemas_extract_schemas_get
    intent: List extraction schemas
    question: Which JSON schemas have I defined for structured data extraction?
  - id: create_schema_extract_schemas_post
    intent: Create an extraction schema
    question: How do I define a JSON Schema that extracts structured data from documents?
  - id: get_schema_extract_schemas__schema_id__get
    intent: Get an extraction schema
    question: What does a particular extraction schema define?
  - id: update_schema_extract_schemas__schema_id__put
    intent: Update an extraction schema
    question: Can I change the JSON Schema a document is extracted against?
  - id: delete_schema_extract_schemas__schema_id__delete
    intent: Delete an extraction schema
    question: How do I remove an extraction schema I no longer use?
  - id: list_documents_extract_documents_get
    intent: List documents for extraction
    question: Which PDF documents have I uploaded for structured extraction?
  - id: upload_document_extract_documents_upload_post
    intent: Upload a document for extraction
    question: How do I upload a PDF so it can be extracted with an extraction schema?
  - id: get_document_extract_documents__document_id__get
    intent: Get an uploaded document
    question: What information is stored about a document I uploaded?
  phrasing_ops: 15
  slug: contextual-ai-extract-api
- baseURL: https://api.contextual.ai/v1
  baseurl_source: declared
  description: The /workspaces API from Contextual AI — 1 operation(s) for /workspaces.
  name: Contextual AI /workspaces API
  phrasing_intents:
  - id: get_consent_workspaces_consent_get
    intent: Get the workspace consent status
    question: Is my workspace currently consented?
  - id: update_consent_workspaces_consent_put
    intent: Update the workspace consent status
    question: How do I change the consent status of my workspace?
  phrasing_ops: 2
  slug: contextual-ai-workspaces-api
artifact_total: 34
asyncapis:
- description: AsyncAPI 2.6 description of Contextual AI's **agent query streaming** surface. Contextual AI does not publish a WebSocket API. The only asynchronous / event-style transport documented at https://docs.
  name: Contextual AI Agent Query Streaming (HTTP + SSE)
  slug: contextual-ai-asyncapi
collections:
- collection_type: open
  name: Contextual AI Platform Agents API
  slug: open-contextual-ai-agents-api
- collection_type: open
  name: Contextual AI Platform Agents Agents Query API
  slug: open-contextual-ai-agents-query-api
- collection_type: open
  name: Contextual AI Platform Agents Datastores API
  slug: open-contextual-ai-datastores-api
- collection_type: open
  name: Contextual AI Platform Agents Documents API
  slug: open-contextual-ai-documents-api
- collection_type: open
  name: Contextual AI Platform Agents Generate API
  slug: open-contextual-ai-generate-api
- collection_type: open
  name: Contextual AI Platform Agents LMUnit API
  slug: open-contextual-ai-lmunit-api
- collection_type: open
  name: Contextual AI Platform Agents Parse API
  slug: open-contextual-ai-parse-api
- collection_type: open
  name: Contextual AI Platform Agents Rerank API
  slug: open-contextual-ai-rerank-api
- collection_type: open
  name: Contextual AI Platform Agents Users API
  slug: open-contextual-ai-users-api
- collection_type: open
  name: Contextual AI Platform API
  slug: open-contextual-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://contextual.ai/pricing
- group: other
  href: https://artifacts.apis.io/contextual-ai/capabilities/contextual-ai-capability-edges.yml
  title: Contextual AI Business Capability Map
  type: CapabilityMap
  url: capabilities/contextual-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contextual-ai/agentic-access/contextual-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contextual-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contextual-ai/security/contextual-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contextual-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contextual-ai/security/contextual-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contextual-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contextual-ai/security/contextual-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contextual-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contextual-ai/authentication/contextual-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contextual-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ContextualAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contextual-ai
- group: company
  title: ''
  type: Website
  url: https://contextual.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.contextual.ai
- group: commercial
  href: https://artifacts.apis.io/contextual-ai/plans/contextual-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contextual-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/contextual-ai/rate-limits/contextual-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contextual-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contextual-ai/finops/contextual-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/contextual-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://contextual.ai/blog
- group: other
  href: https://artifacts.apis.io/contextual-ai/compliance/contextual-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contextual-ai-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://contextual.ai/.well-known/agent-skills/index.json
created: '2026-06-20'
description: Contextual AI is an enterprise RAG platform built around a Grounded Language Model (GLM) engineered to minimize hallucinations. Its REST API exposes end-to-end RAG agents (create, configure, query) plus standalone component APIs - Generate, Rerank, Parse, and LMUnit - over datastores of ingested documents, all authenticated with a Bearer API key.
finops:
- has_sources: true
  method: derived
  name: Contextual AI Finops
  primary_unit: 1m tokens
  service_category: ''
  slug: contextual-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contextual-ai.png
layout: provider
modified: '2026-06-20'
name: Contextual AI
nav: Providers
network: true
overview: 'Contextual AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agents API, Datastores API, Generate API, and 10 more. Tagged areas include Artificial Intelligence, RAG, LLM, Grounded Language Model, and Enterprise.


  The Contextual AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Contextual AI''s developer surface includes pricing, authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Contextual AI Plans Pricing
  plan_count: 9
  slug: contextual-ai-plans-pricing
- name: Contextual AI Price Estimates
  plan_count: 0
  slug: contextual-ai-price-estimates
random_paper: 22
rate_limits:
- limit_count: 6
  name: Contextual AI Rate Limits
  slug: contextual-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Contextual AI — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: contextual-ai-asyncapi-spectral-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 17.9
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.4
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 11.4
    contract_quality: 69.1
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contextual-ai/contextual-ai-2026-06-20T174932.png
security:
- kind: authentication
  name: Contextual AI Authentication
  slug: contextual-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Contextual AI Domain Security
  slug: contextual-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Contextual AI Vulnerability Disclosure
  slug: contextual-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Contextual AI Trust Center
  slug: contextual-ai-trust-center
  summary_line: SOC 2, ISO 27017, PCI DSS, CSA STAR
slug: contextual-ai
tags:
- Artificial Intelligence
- RAG
- LLM
- Grounded Language Model
- Enterprise
- Real-Time
- Foundation Models
website: https://contextual.ai/
---
