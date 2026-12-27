---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Agents API from DialNexa — 2 operation(s) for agents.
  name: DialNexa Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create an agent with a draft version
    question: How do I create a new agent with its first draft version?
  - id: listAgents
    intent: List my organization's agents
    question: Which agents exist in my DialNexa organization?
  - id: updateAgent
    intent: Update an agent's draft version
    question: How do I change the prompt or language of an agent's draft version?
  - id: deleteAgent
    intent: Delete an agent and its versions
    question: How do I delete an agent and all of its versions?
  - id: getAgent
    intent: Get an agent with all its versions
    question: What functions and post-call analysis does a specific agent have?
  - id: reviewAgentPrompt
    intent: Review an agent version's prompt without publishing
    question: Can I review a single agent version's prompt for issues without saving or publishing it?
  - id: acknowledgePromptReviewFinding
    intent: Acknowledge a prompt review finding
    question: How do I dismiss a prompt review finding so it stops showing up?
  phrasing_ops: 7
  slug: dialnexa-agents-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Batch Calls API from DialNexa — 3 operation(s) for batch calls.
  name: DialNexa Batch Calls API
  phrasing_intents:
  - id: createBatchCall
    intent: Upload leads and start a batch call
    question: How do I upload a CSV of leads and start outbound calls?
  - id: listBatchCalls
    intent: List batch call jobs
    question: Which batch calls have I scheduled in DialNexa?
  - id: getBatchCall
    intent: Get a batch call's details
    question: What is the current status of a batch call?
  - id: updateBatchCallStatus
    intent: Pause, resume or cancel a batch call
    question: How do I pause a batch call so it stops making new outbound calls?
  phrasing_ops: 4
  slug: dialnexa-batch-calls-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Calls API from DialNexa — 2 operation(s) for calls.
  name: DialNexa Calls API
  phrasing_intents:
  - id: createCall
    intent: Schedule an outbound call
    question: How do I schedule a single outbound call to a customer?
  - id: listCalls
    intent: List outbound calls
    question: Which outbound calls did my agents make last week?
  - id: getCall
    intent: Get a call's details and transcript
    question: What happened during a specific call, including the transcript?
  phrasing_ops: 3
  slug: dialnexa-calls-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Knowledge Base API from DialNexa — 2 operation(s) for knowledge base.
  name: DialNexa Knowledge Base API
  phrasing_intents:
  - id: createKnowledgeBase
    intent: Create an empty knowledge base
    question: How do I create a new knowledge base for my agents?
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my DialNexa workspace?
  - id: updateKnowledgeBase
    intent: Rename a knowledge base
    question: Can I rename a knowledge base without changing its ID?
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: getKnowledgeBase
    intent: Get a knowledge base
    question: What is the name of one knowledge base?
  phrasing_ops: 5
  slug: dialnexa-knowledge-base-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Languages API from DialNexa — 2 operation(s) for languages.
  name: DialNexa Languages API
  phrasing_intents:
  - id: listLanguages
    intent: List languages available for agents
    question: Which languages can I configure for my agents?
  - id: getLanguage
    intent: Get a language catalog record
    question: What details are stored for one language in the catalog?
  phrasing_ops: 2
  slug: dialnexa-languages-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Organization Folders API from DialNexa — 2 operation(s) for organization folders.
  name: DialNexa Organization Folders API
  phrasing_intents:
  - id: listOrganizationFolders
    intent: List organization folders
    question: Which folders exist in my organization?
  - id: getOrganizationFolder
    intent: Get an organization folder
    question: What are the details of one organization folder?
  phrasing_ops: 2
  slug: dialnexa-organization-folders-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Phone Numbers API from DialNexa — 8 operation(s) for phone numbers.
  name: DialNexa Phone Numbers API
  phrasing_intents:
  - id: listPhoneCountryRules
    intent: List calling rules per country
    question: Which countries have active phone number rules for my workspace?
  - id: listEnabledTelephonyNetworkGroups
    intent: List enabled network groups
    question: Which countries have enabled telephony network groups in my workspace?
  - id: listPhoneNumberPricing
    intent: List phone number rental pricing
    question: How much does it cost to rent a phone number in each country?
  - id: listPhoneNumbers
    intent: List workspace phone numbers
    question: Which phone numbers does my workspace own?
  - id: searchAvailablePhoneNumbers
    intent: Search available phone numbers
    question: Which local or toll-free numbers are available in a country?
  - id: purchasePhoneNumber
    intent: Purchase a phone number
    question: How do I buy a phone number from a telephony provider?
  - id: linkSipTrunk
    intent: Register a bring-your-own number with a SIP trunk
    question: How do I route my own number through a SIP trunk?
  - id: deletePhoneNumber
    intent: Delete a workspace phone number
    question: How do I release a phone number and stop routing through it?
  phrasing_ops: 9
  slug: dialnexa-phone-numbers-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Transcribers API from DialNexa — 3 operation(s) for transcribers.
  name: DialNexa Transcribers API
  phrasing_intents:
  - id: listTranscribers
    intent: List speech-to-text transcribers
    question: Which speech-to-text transcribers can my agents use?
  - id: listFallbackTranscribers
    intent: List fallback speech-to-text transcribers
    question: Which transcribers can fall back to when the primary STT fails?
  - id: getTranscriber
    intent: Get a speech-to-text transcriber
    question: How do I look up one STT transcriber by ID?
  phrasing_ops: 3
  slug: dialnexa-transcribers-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Voices API from DialNexa — 5 operation(s) for voices.
  name: DialNexa Voices API
  phrasing_intents:
  - id: listVoices
    intent: List text-to-speech voices
    question: Which text-to-speech voices are available for a given language?
  - id: listVoiceAccents
    intent: List accents available across voices
    question: What accent values exist across the available voices?
  - id: listSpeechToSpeechVoices
    intent: List speech-to-speech voices
    question: Which voices support speech-to-speech mode?
  - id: getVoice
    intent: Get a voice's details
    question: How do I look up one voice's details by ID?
  - id: listVoiceLanguages
    intent: List languages a voice supports
    question: Which languages does a given voice support?
  phrasing_ops: 5
  slug: dialnexa-voices-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Webhooks API from DialNexa — 2 operation(s) for webhooks.
  name: DialNexa Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a new webhook URL
    question: How do I send call-ended events to my own endpoint?
  - id: listWebhooks
    intent: List my webhook registrations
    question: Which webhook URLs have I registered?
  - id: updateWebhook
    intent: Update a webhook's URL, events or status
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop events being delivered to a webhook?
  - id: getWebhook
    intent: Get a webhook registration
    question: What URL and events does a specific webhook use?
  phrasing_ops: 5
  slug: dialnexa-webhooks-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Workflow Leads API from DialNexa — 4 operation(s) for workflow leads.
  name: DialNexa Workflow Leads API
  phrasing_intents:
  - id: uploadWorkflowLeads
    intent: Upload leads into a workflow
    question: How do I bulk enroll leads into a workflow?
  - id: listWorkflowLeads
    intent: List leads enrolled in a workflow
    question: Which leads are enrolled in my workflow?
  - id: listWorkflowLeadVariableKeys
    intent: Get dynamic variable keys from workflow leads
    question: What dynamic variables have been discovered across my workflow leads?
  - id: deleteWorkflowLead
    intent: Remove a lead from a workflow
    question: How do I stop a lead from advancing in a workflow?
  - id: getWorkflowLeadHistory
    intent: Get a lead's execution history
    question: How did a specific lead progress through my workflow?
  phrasing_ops: 5
  slug: dialnexa-workflow-leads-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Workflows API from DialNexa — 3 operation(s) for workflows.
  name: DialNexa Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows in my workspace
    question: Which workflows are available in my DialNexa workspace?
  - id: getWorkflow
    intent: Get a workflow's details and state
    question: What is the current lifecycle state of a workflow?
  - id: updateWorkflowStatus
    intent: Activate, pause or resume a workflow
    question: How do I activate a workflow so it starts processing leads?
  phrasing_ops: 3
  slug: dialnexa-workflows-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The LLMs API from DialNexa — 3 operation(s) for llms.
  name: DialNexa LL Ms API
  phrasing_intents:
  - id: listLlms
    intent: List all available LLMs
    question: Which large language models can I configure agents with?
  - id: listFallbackLlms
    intent: List fallback LLMs
    question: Which models can I set as a fallback for agents?
  - id: getLlm
    intent: Get an LLM's details
    question: What are the details of one specific large language model?
  phrasing_ops: 3
  slug: dialnexa-llms-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Agent Builder API from DialNexa — 7 operation(s) for agent builder.
  name: DialNexa Agent Builder API
  phrasing_intents:
  - id: classifyAgentBlueprint
    intent: Recommend an agent type from a blueprint
    question: Which agent type does my structured blueprint answers recommend?
  - id: recommendAgentType
    intent: Recommend an agent type from plain text
    question: What agent type should I build from a plain-language description?
  - id: getAgentBuilderInventory
    intent: List the agent builder's model and language catalog
    question: Which LLMs and languages can I use to build an agent?
  - id: runAgentBuilder
    intent: Build an agent configuration from structured answers
    question: How do I generate a draft agent configuration from structured answers?
  - id: streamAgentBuilder
    intent: Stream an agent build as it happens
    question: Can I stream an agent build so I don't time out?
  - id: generateAgentObjectives
    intent: Draft call objectives for an agent
    question: What objectives should an agent achieve on each call?
  - id: generateAgentTone
    intent: Draft an agent tone and inferred locale
    question: What tone should my agent use, and what locale is inferred?
  phrasing_ops: 7
  slug: dialnexa-agent-builder-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Authentication API from DialNexa — 1 operation(s) for authentication.
  name: DialNexa Authentication API
  phrasing_intents:
  - id: validateApiKey
    intent: Check that an API key is valid
    question: Is my API key still valid?
  phrasing_ops: 1
  slug: dialnexa-authentication-api
artifact_total: 26
asyncapis:
- description: ''
  name: Dialnexa Webhooks
  slug: dialnexa-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dialnexa/capabilities/dialnexa-capability-edges.yml
  title: DialNexa Business Capability Map
  type: CapabilityMap
  url: capabilities/dialnexa-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://dialnexa.com/blogs/feed/
- group: auth
  href: https://artifacts.apis.io/dialnexa/security/dialnexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialnexa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dialnexa/authentication/dialnexa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialnexa-authentication.yml
- group: other
  href: https://artifacts.apis.io/dialnexa/well-known/dialnexa-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/dialnexa-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/dialnexa/llms/dialnexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialnexa-llms.txt
- group: company
  title: ''
  type: Website
  url: https://dialnexa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialnexa.com/docs
- group: commercial
  href: https://artifacts.apis.io/dialnexa/plans/dialnexa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialnexa-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dialnexa/mcp/dialnexa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialnexa-mcp.yml
- group: build
  href: https://artifacts.apis.io/dialnexa/mcp/dialnexa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dialnexa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialnexa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/asyncapi/dialnexa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dialnexa-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dialnexa/well-known/dialnexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialnexa-well-known.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/conformance/dialnexa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialnexa-conformance.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/errors/dialnexa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialnexa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/lifecycle/dialnexa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialnexa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dialnexa/lifecycle/dialnexa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dialnexa-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dialnexa/scopes/dialnexa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dialnexa-scopes.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/conventions/dialnexa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialnexa-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dialnexa/rate-limits/dialnexa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialnexa-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/dialnexa/packages/dialnexa-packages.yml
  title: ''
  type: Packages
  url: packages/dialnexa-packages.yml
- group: build
  href: https://artifacts.apis.io/dialnexa/packages/dialnexa-packages.yml
  title: ''
  type: SDKs
  url: packages/dialnexa-packages.yml
- group: start
  href: https://artifacts.apis.io/dialnexa/sandbox/dialnexa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dialnexa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/data-model/dialnexa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialnexa-data-model.yml
- group: other
  href: https://artifacts.apis.io/dialnexa/overlays/dialnexa-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialnexa-api-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://dialnexa.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dialnexa.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://dialnexa.com/docs/api-reference/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialnexa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialnexa.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://dialnexa.com/blogs/
- group: start
  title: ''
  type: SignUp
  url: https://app.dialnexa.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dialnexa
- group: operate
  title: ''
  type: Support
  url: https://dialnexa.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://dialnexa.com/pricing
- group: commercial
  href: https://artifacts.apis.io/dialnexa/terms/dialnexa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dialnexa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dialnexa/privacy/dialnexa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dialnexa-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dialnexa.com/.well-known/agent-skills/index.json
created: '2026-08-21'
description: DialNexa is a Voice AI agents platform for sales calls, lead qualification, follow-ups, meeting booking, collections and support workflows, with a strong focus on Indian-market multilingual calling (English, Hindi, Hinglish, Marathi, Kannada, Gujarati, Tamil, Telugu, Bengali and mixed-language calls). The public contract is an OpenAPI 3.0 document of 43 paths and 56 operations served from api.dialnexa.com with bearer authentication. DialNexa publishes an RFC 9727 api-catalog as a proper application/linkset+json document, two llms.txt files (a site index and a 90KB documentation index), an auth.md written explicitly for AI agents and automation systems describing how API keys are provisioned, an official remote MCP server at api.dialnexa.com/v1/mcp (OAuth 2.1 with PKCE, 97 documented tools), and a provider-published Agent Skill served from /.well-known/agent-skills/.
finops:
- has_sources: true
  method: derived
  name: DialNexa Finops
  primary_unit: minute
  service_category: ''
  slug: dialnexa-finops
  template: false
layout: provider
mcp_servers:
- description: Official hosted remote MCP server for the DialNexa Voice AI platform. Implements stateless MCP Streamable HTTP at https://api.dialnexa.com/v1/mcp with OAuth 2.1 (authorization-code + PKCE, workspace s
  name: DialNexa MCP Server
  slug: dialnexa-mcp-server
modified: '2026-10-06'
name: DialNexa
nav: Providers
network: true
overview: 'DialNexa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Batch Calls API, Calls API, and 12 more. Tagged areas include Voice AI, AI Agents, Telephony, Lead Qualification, and Multilingual.


  The DialNexa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DialNexa''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: DialNexa Plans Pricing
  plan_count: 5
  slug: dialnexa-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: DialNexa Rate Limits
  slug: dialnexa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: DialNexa API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 13
  slug: dialnexa-rules
scopes:
- name: DialNexa Scopes
  scope_count: 4
  slug: dialnexa-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 17.9
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.5
    catalog_earned_first_party: 20.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 65.1
    developer_ergonomics: 58.1
    discoverability: 81.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 86.7
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dialnexa/dialnexa-2026-09-02T145252.png
security:
- kind: authentication
  name: DialNexa Authentication
  slug: dialnexa-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: DialNexa Domain Security
  slug: dialnexa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: dialnexa-run-batch-campaign
  slug: dialnexa-run-batch-campaign
  url: https://artifacts.apis.io/dialnexa/skills/dialnexa-run-batch-campaign.md
- name: dialnexa-trigger-outbound-call
  slug: dialnexa-trigger-outbound-call
  url: https://artifacts.apis.io/dialnexa/skills/dialnexa-trigger-outbound-call.md
slug: dialnexa
tags:
- Voice AI
- AI Agents
- Telephony
- Lead Qualification
- Multilingual
website: https://dialnexa.com
---
