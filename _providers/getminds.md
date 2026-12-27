---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, agent-native MCP server (streamable-http) exposing 23 published tools for creating grounded Audiences, planning and running multi-question Studies, asking standalone questions, heatmaps, summa
  name: Minds MCP Server
  slug: minds-mcp-server
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Agent Runs API from Minds — 3 operation(s) for agent runs.
  name: Minds Agent Runs API
  phrasing_intents:
  - id: cancelAgentRun
    intent: Cancel a durable agent run
    question: How do I stop a long-running agent run that's stuck?
  - id: listAgentRunEvents
    intent: Replay events of a durable run
    question: Can I replay the step-by-step events of a durable run?
  - id: getAgentRun
    intent: Get the status of a durable run
    question: Has my durable agent run finished yet?
  phrasing_ops: 3
  slug: getminds-agent-runs-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The API Keys API from Minds — 2 operation(s) for api keys.
  name: Minds API Keys API
  phrasing_intents:
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I rotate an API key by deleting the old one?
  - id: listApiKeys
    intent: List API keys
    question: Which API keys does my account have?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my integration?
  phrasing_ops: 3
  slug: getminds-api-keys-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Audiences API from Minds — 24 operation(s) for audiences.
  name: Minds Audiences API
  phrasing_intents:
  - id: deleteAudience
    intent: Delete an Audience and its member Minds
    question: How do I permanently delete an Audience?
  - id: getAudience
    intent: Get an Audience with its Minds and formations
    question: How do I see the Minds in an Audience and their cohort profiles?
  - id: updateAudience
    intent: Rename an Audience or change its sharing
    question: How do I rename an Audience?
  - id: downloadAudienceExport
    intent: Download an Audience export
    question: How do I download a full export of an Audience?
  - id: getAudienceExportStatus
    intent: Check an Audience export's status
    question: Has the Audience export finished?
  - id: exportAudienceBrief
    intent: Export an Audience brief
    question: How do I export a brief version of an Audience?
  - id: unfollowAudience
    intent: Unfollow a public Audience
    question: How do I stop following a public Audience?
  - id: followAudience
    intent: Follow a public Audience
    question: How do I follow a public Audience?
  phrasing_ops: 30
  slug: getminds-audiences-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Auth API from Minds — 1 operation(s) for auth.
  name: Minds Auth API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Identify the user behind an API key
    question: Which account does my API key belong to?
  phrasing_ops: 1
  slug: getminds-auth-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Chat API from Minds — 4 operation(s) for chat.
  name: Minds Chat API
  phrasing_intents:
  - id: deleteChat
    intent: Delete a stateful chat
    question: How do I permanently delete a finished conversation and its messages?
  - id: sendChatMessage
    intent: Send a message to a chat
    question: How do I append a message to a stateful chat and get the reply?
  - id: createChat
    intent: Start a stateful chat
    question: How do I start a persistent chat that remembers the conversation?
  - id: createMindCompletion
    intent: Get a Mind's stateless reply
    question: Can I send a chat to a Mind without keeping state on the server?
  phrasing_ops: 4
  slug: getminds-chat-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Knowledge API from Minds — 5 operation(s) for knowledge.
  name: Minds Knowledge API
  phrasing_intents:
  - id: deleteMindKnowledgeItem
    intent: Delete a knowledge item
    question: How do I permanently remove a knowledge item from a Mind?
  - id: updateMindKnowledgeItem
    intent: Rename a knowledge item's description
    question: How do I change the description on a knowledge item?
  - id: getMindKnowledgeItemStatus
    intent: Check a knowledge item's ingestion status
    question: Has a knowledge item finished processing and is it ready for retrieval?
  - id: enrichMindKnowledge
    intent: Add knowledge to a Mind from keywords
    question: How do I add knowledge to a Mind by searching keywords?
  - id: listMindKnowledge
    intent: List a Mind's knowledge items
    question: What files, links and sources are attached to a Mind?
  - id: addMindKnowledge
    intent: Upload a file to a Mind's knowledge
    question: How do I attach a PDF or image to one of my Minds?
  - id: getMindKnowledgePatterns
    intent: Get a Mind's thinking patterns by framework
    question: Which psychological frameworks does a Mind's knowledge reflect?
  phrasing_ops: 7
  slug: getminds-knowledge-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Meta API from Minds — 1 operation(s) for meta.
  name: Minds Meta API
  phrasing_intents:
  - id: getOpenApiDocument
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the Minds API?
  phrasing_ops: 1
  slug: getminds-meta-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Minds API from Minds — 12 operation(s) for minds.
  name: Minds Minds API
  phrasing_intents:
  - id: deleteMind
    intent: Delete a Mind
    question: How do I permanently delete a Mind I own?
  - id: getMind
    intent: Get a Mind's details
    question: What does a particular Mind know, and how is it set up?
  - id: updateMind
    intent: Update a Mind
    question: How do I change a Mind's name or description?
  - id: downloadMindExport
    intent: Download a Mind persona export
    question: Can I download a Mind's persona profile as a PDF or Markdown file?
  - id: getMindExportStatus
    intent: Check a Mind persona export job
    question: Has the persona profile export for a Mind finished?
  - id: exportMindPersona
    intent: Export a Mind persona profile
    question: How do I generate a branded persona profile for a Mind?
  - id: listMindPatterns
    intent: List a Mind's raw knowledge patterns
    question: What raw patterns were extracted from a Mind's knowledge?
  - id: regenerateMindEmbeddings
    intent: Rebuild a Mind's knowledge index
    question: How do I rebuild the knowledge index for a Mind?
  phrasing_ops: 16
  slug: getminds-minds-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Models API from Minds — 1 operation(s) for models.
  name: Minds Models API
  phrasing_intents:
  - id: listModelConnections
    intent: List my team's model connections
    question: Which AI models is my team connected to?
  phrasing_ops: 1
  slug: getminds-models-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Research API from Minds — 5 operation(s) for research.
  name: Minds Research API
  phrasing_intents:
  - id: listResearchMethods
    intent: List research methods
    question: Which research methods are available to my study?
  - id: previewStudyResearchPlan
    intent: Preview or revise a study research plan
    question: How do I draft a research plan for a study before running it?
  - id: getStudyResearchStudy
    intent: Get a study research run
    question: What is the status of a research run I already confirmed?
  - id: runStudyQuestions
    intent: Confirm and run a research plan
    question: How do I execute a research plan I've confirmed?
  - id: getStudySemanticSummary
    intent: Get a study semantic summary
    question: What does the semantic summary of my study say?
  - id: refreshStudySemanticSummary
    intent: Generate or refresh a study summary
    question: How do I generate a new semantic summary for a study?
  phrasing_ops: 6
  slug: getminds-research-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Studies API from Minds — 18 operation(s) for studies.
  name: Minds Studies API
  phrasing_intents:
  - id: deleteStudy
    intent: Delete a study
    question: How do I delete a study I no longer need?
  - id: getStudy
    intent: Get a study and its Minds
    question: How do I see the Minds and messages in a study?
  - id: getStudyAnalytics
    intent: Get a study's scale and categorical stats
    question: What scale and categorical statistics does a study produce?
  - id: askStudy
    intent: Ask a question to a study's Minds
    question: How do I ask a question to all Minds in a study?
  - id: downloadStudyExport
    intent: Download a study export
    question: How do I download a completed study export?
  - id: getStudyExportStatus
    intent: Check a study export job
    question: Has my study export finished?
  - id: exportStudy
    intent: Queue a study export
    question: How do I queue a study export?
  - id: downloadStudyWebsiteHeatmapExport
    intent: Download a website heatmap export
    question: How do I download a website heatmap archive for a study?
  phrasing_ops: 22
  slug: getminds-studies-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Study Drafts API from Minds — 3 operation(s) for study drafts.
  name: Minds Study Drafts API
  phrasing_intents:
  - id: deleteStudyDraft
    intent: Delete a study draft
    question: How do I delete a study draft I no longer need?
  - id: getStudyDraft
    intent: Get a study draft
    question: How do I fetch a study draft I'm planning?
  - id: updateStudyDraft
    intent: Save changes to a study draft
    question: How do I save edits to a study draft?
  - id: consumeStudyDraft
    intent: Consume a study draft after launch
    question: How do I close a study draft once the study is live?
  - id: listStudyDrafts
    intent: List active study drafts
    question: Which study drafts do I have open?
  - id: createStudyDraft
    intent: Create a study draft
    question: How do I start a new study planning snapshot?
  phrasing_ops: 6
  slug: getminds-study-drafts-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Study Runs API from Minds — 1 operation(s) for study runs.
  name: Minds Study Runs API
  phrasing_intents:
  - id: listStudyRuns
    intent: List a study's durable runs
    question: Which durable runs have been run on a Minds study?
  - id: createStudyRun
    intent: Run a question against a study's audience
    question: How do I ask a question of a Minds study's audience?
  phrasing_ops: 2
  slug: getminds-study-runs-api
- baseURL: https://getminds.ai/api/v1
  baseurl_source: declared
  description: The Study Templates API from Minds — 3 operation(s) for study templates.
  name: Minds Study Templates API
  phrasing_intents:
  - id: deleteStudyTemplate
    intent: Delete a personal study template
    question: How do I delete a study template I no longer need?
  - id: getStudyTemplate
    intent: Get one of my personal study templates
    question: How do I open a study template I saved?
  - id: updateStudyTemplate
    intent: Rename or replace a study template
    question: How do I rename a study template?
  - id: instantiateStudyTemplate
    intent: Create a draft from a study template
    question: How do I turn a study template into a new research draft?
  - id: listStudyTemplates
    intent: List my personal study templates
    question: What study templates have I saved?
  - id: saveStudyTemplate
    intent: Save a custom study template
    question: How do I save a custom study template?
  phrasing_ops: 6
  slug: getminds-study-templates-api
- baseURL: https://api.getminds.ai
  baseurl_source: declared
  description: The ACP API from Minds — 4 operation(s) for acp.
  name: Minds ACP API
  phrasing_intents:
  - id: getAcpCheckout
    intent: Read an ACP checkout session
    question: What are the details of an ACP checkout session?
  - id: updateAcpCheckout
    intent: Refresh an ACP checkout session
    question: How do I refresh an ACP checkout session?
  - id: cancelAcpCheckout
    intent: Cancel an ACP checkout session
    question: How do I cancel an ACP checkout session?
  - id: completeAcpCheckout
    intent: Check completion of an ACP checkout
    question: Has the buyer finished the ACP checkout?
  - id: createAcpCheckout
    intent: Create an ACP hosted checkout
    question: How do I create a hosted checkout for a subscription?
  phrasing_ops: 5
  slug: getminds-acp-api
- baseURL: https://api.getminds.ai
  baseurl_source: declared
  description: The Billing API from Minds — 3 operation(s) for billing.
  name: Minds Billing API
  phrasing_intents:
  - id: getBillingCatalog
    intent: Read the billing catalog
    question: What subscription and credit options are available to me?
  - id: startBillingCheckout
    intent: Start a billing checkout
    question: How do I start a subscription checkout?
  - id: payBillingInvoice
    intent: Pay a billing invoice
    question: How do I pay an open invoice with Minds Payment Protocol?
  phrasing_ops: 3
  slug: getminds-billing-api
- baseURL: https://api.getminds.ai
  baseurl_source: declared
  description: The Events API from Minds — 3 operation(s) for events.
  name: Minds Events API
  phrasing_intents:
  - id: listReadinessEvents
    intent: List audience and study readiness events
    question: Which audience creation or study readiness events have been sent to my webhook?
  - id: subscribeReadinessEvent
    intent: Subscribe to an audience or study readiness event
    question: How do I get a webhook when an audience is created?
  - id: unsubscribeReadinessEvent
    intent: Unsubscribe from a readiness event
    question: How do I stop receiving readiness webhooks?
  phrasing_ops: 3
  slug: getminds-events-api
- baseURL: https://api.getminds.ai
  baseurl_source: declared
  description: The Integrations API from Minds — 1 operation(s) for integrations.
  name: Minds Integrations API
  phrasing_intents:
  - id: exportFigmaFeedback
    intent: Post a study's feedback as Figma comments
    question: How do I post completed study feedback as native Figma comments?
  phrasing_ops: 1
  slug: getminds-integrations-api
- baseURL: https://api.getminds.ai
  baseurl_source: declared
  description: The Support API from Minds — 1 operation(s) for support.
  name: Minds Support API
  phrasing_intents:
  - id: listStaffAudienceSupport
    intent: List staff support audiences
    question: Which audiences can staff support access?
  phrasing_ops: 1
  slug: getminds-support-api
- baseURL: https://api.getminds.ai
  baseurl_source: declared
  description: The Uploads API from Minds — 1 operation(s) for uploads.
  name: Minds Uploads API
  phrasing_intents:
  - id: importUploads
    intent: Import files from URLs into storage
    question: How do I import a chat host's download link into Minds storage?
  phrasing_ops: 1
  slug: getminds-uploads-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/getminds/capabilities/getminds-capability-edges.yml
  title: Minds Business Capability Map
  type: CapabilityMap
  url: capabilities/getminds-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/getminds/overlays/getminds-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getminds-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://getminds.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getminds.ai/docs/api/overview
- group: docs
  title: ''
  type: Documentation
  url: https://getminds.ai/docs/api/overview
- group: docs
  title: ''
  type: APIReference
  url: https://getminds.ai/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://getminds.ai/docs/api/overview
- group: operate
  title: ''
  type: Support
  url: https://getminds.ai/guide
- group: company
  title: ''
  type: Blog
  url: https://getminds.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getminds.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getminds.ai/settings/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getminds.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getminds.ai/legal/dataprivacy
- group: operate
  href: https://artifacts.apis.io/getminds/lifecycle/getminds-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/getminds-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/getminds/mcp/getminds-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getminds-mcp.yml
- group: build
  href: https://artifacts.apis.io/getminds/mcp/getminds-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getminds-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/getminds/scopes/getminds-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getminds-scopes.yml
- group: agent
  href: https://artifacts.apis.io/getminds/llms/getminds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getminds-llms.txt
- group: agent
  href: https://artifacts.apis.io/getminds/well-known/getminds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getminds-well-known.yml
- group: auth
  href: https://artifacts.apis.io/getminds/authentication/getminds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getminds-authentication.yml
- group: design
  href: https://artifacts.apis.io/getminds/conventions/getminds-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getminds-conventions.yml
- group: design
  href: https://artifacts.apis.io/getminds/conventions/getminds-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getminds-conventions.yml
- group: design
  href: https://artifacts.apis.io/getminds/conformance/getminds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getminds-conformance.yml
- group: design
  href: https://artifacts.apis.io/getminds/errors/getminds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getminds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getminds/data-model/getminds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getminds-data-model.yml
- group: design
  href: https://artifacts.apis.io/getminds/lifecycle/getminds-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getminds-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/getminds/security/getminds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getminds-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/getminds/rate-limits/getminds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getminds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getminds/plans/getminds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getminds-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/getminds/packages/getminds-packages.yml
  title: ''
  type: Packages
  url: packages/getminds-packages.yml
- group: agent
  href: https://artifacts.apis.io/getminds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/getminds/regulatory/getminds-regulatory-posture.yml
  title: ''
  type: Subprocessors
  url: regulatory/getminds-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/getminds/regulatory/getminds-regulatory-posture.yml
  title: ''
  type: DataResidency
  url: regulatory/getminds-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/getminds/regulatory/getminds-regulatory-posture.yml
  title: ''
  type: DataSubjectRequest
  url: regulatory/getminds-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/getminds/terms/getminds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getminds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getminds/privacy/getminds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getminds-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getminds/eligibility/getminds-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getminds-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getminds/ai-preferences/getminds-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getminds-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getminds/data-license/getminds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getminds-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getminds.ai/.well-known/agent-skills/index.json
created: '2026-09-20'
description: Minds (getminds.ai) is an end-to-end platform for commercial synthetic market research. Brand, agency, product and insights teams build reusable AI Audiences grounded in their own research and public sources, then run in-depth interviews, questionnaires, concept and message tests, MaxDiff/conjoint methods, and segment comparisons in a single Study — from audience creation through analysis and export. Minds ships a public v1 REST API (OpenAPI 3.1.0, 103 operations), a hosted MCP server (23 published tools, OAuth 2.0 / API key), and an agent integration guide. Operated by Art of X UG (Berlin, Germany) with EU (Frankfurt/ Stockholm) data residency and a full GDPR posture.
finops:
- has_sources: true
  method: derived
  name: Minds Finops
  primary_unit: response
  service_category: ''
  slug: getminds-finops
  template: false
image: https://getminds.ai/images/preview.webp
layout: provider
mcp_servers:
- description: Build synthetic Audiences and run Studies for concept testing, message testing, and segment comparison.
  name: Minds MCP Server
  slug: minds-ai
modified: '2026-09-20'
name: Minds
nav: Providers
network: true
overview: 'Minds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent Runs API, API Keys API, Audiences API, and 18 more. Tagged areas include Synthetic Research, Market Research, Surveys, User Research, and Marketing Analytics.


  The Minds catalog on APIs.io includes 1 Spectral governance ruleset.


  Minds'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Minds Plans Pricing
  plan_count: 3
  slug: getminds-plans-pricing
- name: Minds Price Estimates
  plan_count: 0
  slug: getminds-price-estimates
random_paper: 19
rate_limits:
- limit_count: 1
  name: Minds Rate Limits
  slug: getminds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Minds API Rules
  rule_count: 63
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 15
  slug: getminds-rules
scopes:
- name: Minds Scopes
  scope_count: 8
  slug: getminds-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.26
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 61.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 70.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getminds/getminds-2026-10-11T104858.png
security:
- kind: authentication
  name: Minds Authentication
  slug: getminds-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Minds Domain Security
  slug: getminds-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: getminds-ask-study
  slug: getminds-ask-study
  url: https://artifacts.apis.io/getminds/skills/getminds-ask-study.md
- name: getminds-audience-to-study
  slug: getminds-audience-to-study
  url: https://artifacts.apis.io/getminds/skills/getminds-audience-to-study.md
slug: getminds
tags:
- Synthetic Research
- Market Research
- Surveys
- User Research
- Marketing Analytics
- AI Personas
- MCP
- Agent-Native
- GDPR
website: https://getminds.ai
---
