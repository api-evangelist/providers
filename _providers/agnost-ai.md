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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Alert configuration and monitoring
  name: Agnost AI Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List alert rules
    question: Which alert rules are configured in my Agnost AI organization?
  - id: createAlert
    intent: Create an alert rule
    question: How do I create an alert that fires when a metric crosses a threshold?
  - id: getAlert
    intent: Get an alert rule
    question: What SQL and threshold does a specific alert rule use?
  - id: updateAlert
    intent: Update an alert rule
    question: How do I change the SQL or threshold of an existing alert?
  - id: deleteAlert
    intent: Delete an alert rule
    question: How do I permanently remove an alert rule?
  - id: toggleAlert
    intent: Turn an alert rule on or off
    question: How do I temporarily pause an alert without deleting it?
  - id: getAlertHistory
    intent: Get an alert's execution history
    question: Did my alert fire in the last few hours?
  - id: generateAlertQuery
    intent: Turn plain English into alert SQL
    question: How do I write an alert rule in plain English and get SQL back?
  phrasing_ops: 15
  slug: agnost-ai-alerts-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: API key management
  name: Agnost AI API Keys API
  phrasing_intents:
  - id: listAPIKeys
    intent: List API keys
    question: Which API keys exist for my organization?
  - id: createAPIKey
    intent: Create an API key
    question: How do I generate a new API key for my organization?
  - id: deleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key my team no longer uses?
  phrasing_ops: 3
  slug: agnost-ai-api-keys-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: OAuth authentication callbacks
  name: Agnost AI Auth API
  phrasing_intents:
  - id: googleOAuthCallbackGet
    intent: Complete Google OAuth login (redirect)
    question: How do I finish signing in with Google after the OAuth redirect?
  - id: googleOAuthCallbackPost
    intent: Complete Google OAuth login (JSON)
    question: Can I get the Google OAuth login result back as JSON instead of a redirect?
  - id: slackOAuthCallback
    intent: Complete Slack OAuth login
    question: How do I finish signing in with Slack after the OAuth redirect?
  phrasing_ops: 3
  slug: agnost-ai-auth-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Stripe billing management
  name: Agnost AI Billing API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Start a Stripe checkout for billing
    question: How do I send a customer to Stripe checkout to pay for a plan?
  - id: createPortalSession
    intent: Open the Stripe billing portal
    question: How does a customer manage their subscription and payment method?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 3
  slug: agnost-ai-billing-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: LLM-based classification operations
  name: Agnost AI Classification API
  phrasing_intents:
  - id: runIntentClassification
    intent: Classify agent conversations by intent
    question: How do I group my agent conversations by user intent?
  - id: runSOPClassification
    intent: Classify agent conversations by SOP
    question: How do I check whether agent conversations follow SOP steps?
  - id: runSpotlightLLMQuery
    intent: Ask an LLM to spotlight conversations
    question: Can I ask the agent analytics a free-text question about conversations?
  - id: runClassification
    intent: Classify conversations by type
    question: Is there one endpoint that routes to intent, SOP or spotlight classification?
  phrasing_ops: 4
  slug: agnost-ai-classification-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: External integrations (Slack)
  name: Agnost AI Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connections
    question: Which connections are set up in my Agnost AI org?
  - id: initiateSlackOAuth
    intent: Start a Slack connection
    question: How do I connect my Slack workspace to Agnost AI?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I remove a connection I no longer use?
  - id: sendSlackMessage
    intent: Send a message via a Slack connection
    question: Can I post a message into Slack through a saved connection?
  phrasing_ops: 4
  slug: agnost-ai-connections-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Conversation message and span retrieval
  name: Agnost AI Conversations API
  phrasing_intents:
  - id: getConversationMessages
    intent: List the messages in a conversation
    question: What did the user and agent say in a particular conversation?
  - id: getConversationSpans
    intent: Get the trace spans of a conversation
    question: Which LLM calls and tool calls happened in a conversation?
  - id: getConversationAudio
    intent: Get a playback URL for a conversation's audio
    question: How do I play back the recorded audio of a voice conversation?
  - id: getConversationDetail
    intent: Get messages and spans for a conversation together
    question: Can I see both messages and trace spans for a conversation in one call?
  - id: spotlightSearch
    intent: Search conversations with a semantic query
    question: Can I find conversations by meaning instead of keywords?
  - id: getIntentKeywords
    intent: Extract intent keywords from conversations
    question: What intents are users expressing in my conversations?
  phrasing_ops: 6
  slug: agnost-ai-conversations-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Analytics and metrics for the dashboard
  name: Agnost AI Dashboard API
  phrasing_intents:
  - id: getDashboardMetrics
    intent: Get dashboard metrics
    question: How are my agents performing overall?
  - id: getLoginSummary
    intent: Generate a login summary
    question: What did users do in the last 48 hours?
  - id: getUserStories
    intent: Get user stories (conversations)
    question: What did users say to my agents?
  - id: getToolStats
    intent: Get tool usage statistics
    question: Which tools are my agents using most?
  - id: getToolCheckpointStats
    intent: Get tool checkpoint timing statistics
    question: How long do my agents spend at each tool checkpoint?
  - id: getToolTimeSeries
    intent: Get tool usage over time
    question: How has tool usage trended over time?
  - id: getToolErrorDistribution
    intent: Get error distribution by tool
    question: Which tools throw the most errors?
  - id: getErrors
    intent: Get error events
    question: What errors have my agents hit recently?
  phrasing_ops: 20
  slug: agnost-ai-dashboard-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: First-run helpers used during organization setup
  name: Agnost AI Onboarding API
  phrasing_intents:
  - id: onboardingDescribeProduct
    intent: Generate a product description from a website
    question: How do I get a product description for my company's website without writing it myself?
  - id: onboardingSuggestIntents
    intent: Suggest intents to track for a product
    question: What bug reports and feature requests should I start tracking for my product?
  phrasing_ops: 2
  slug: agnost-ai-onboarding-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Organization management
  name: Agnost AI Organizations API
  phrasing_intents:
  - id: getProfile
    intent: Get the current user's profile
    question: Which user am I logged in as?
  - id: listOrganizations
    intent: List organizations
    question: What organizations do I belong to?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: updateOrganization
    intent: Rename an organization
    question: Can I rename an organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getOrgDisplayID
    intent: Get the public display ID of the active organization
    question: What public display ID does my organization have?
  - id: listOrgMembers
    intent: List members of an organization
    question: Who are the members of an organization?
  - id: addOrgMember
    intent: Add a member to an organization
    question: How do I invite a teammate to an organization?
  phrasing_ops: 12
  slug: agnost-ai-organizations-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Event ingestion endpoints used by SDKs
  name: Agnost AI SDK API
  phrasing_intents:
  - id: captureSession
    intent: Start a session for a conversation
    question: How do I begin capturing a conversation between a user and an agent?
  - id: captureEvent
    intent: Record a turn or tool call
    question: How do I record a single turn between user and agent?
  phrasing_ops: 2
  slug: agnost-ai-sdk-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Sentiment and intent analysis
  name: Agnost AI Sentiments API
  phrasing_intents:
  - id: listSentiments
    intent: List sentiment intent configs
    question: Which sentiment intents are configured for my agents?
  - id: createSentiment
    intent: Create a sentiment intent config
    question: How do I add a new sentiment intent for my agents?
  - id: updateSentiment
    intent: Update a sentiment intent config
    question: Can I rename or deactivate an existing sentiment intent?
  - id: deleteSentiment
    intent: Delete a sentiment intent config
    question: How do I remove a sentiment intent I no longer use?
  - id: getSentimentStats
    intent: Get sentiment distribution stats
    question: What is the overall sentiment distribution across my agents?
  - id: getMessagesByTag
    intent: Get messages tagged with an intent
    question: Which user messages match a given sentiment intent?
  - id: getTagTimeline
    intent: Get a sentiment tag's timeline
    question: How has a single sentiment intent's usage changed over time?
  - id: getBatchTagTimelines
    intent: Get timelines for several sentiment tags
    question: Can I compare timelines for multiple sentiment intents at once?
  phrasing_ops: 10
  slug: agnost-ai-sentiments-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Standard Operating Procedures
  name: Agnost AI SOPs API
  phrasing_intents:
  - id: listSOPs
    intent: List SOPs
    question: Which SOPs are defined in my Agnost AI org?
  - id: createSOP
    intent: Create an SOP
    question: How do I define a new SOP for my agents?
  - id: updateSOP
    intent: Update an SOP
    question: How do I rename an existing SOP?
  - id: deleteSOP
    intent: Delete an SOP
    question: How do I remove an SOP I no longer use?
  - id: getSOPViolations
    intent: List messages that violated SOPs
    question: Which messages broke my SOPs?
  - id: getSOPStats
    intent: Get SOP violation counts
    question: How many messages violated each SOP?
  - id: getMessagesBySOP
    intent: Get messages that matched a SOP violation
    question: What assistant messages matched a specific SOP violation?
  - id: getSOPTimeline
    intent: Get a timeline of one SOP violation
    question: How did one SOP violation unfold over time?
  phrasing_ops: 10
  slug: agnost-ai-sops-api
- baseURL: https://api.agnost.ai
  baseurl_source: declared
  description: Health checks, webhooks, internal endpoints
  name: Agnost AI System API
  phrasing_intents:
  - id: healthCheck
    intent: Check the Agnost AI service health
    question: Is the Agnost AI service up and responding?
  - id: stripeWebhook
    intent: Receive Stripe payment webhook events
    question: How does Stripe notify Agnost AI about payment events?
  phrasing_ops: 2
  slug: agnost-ai-system-api
artifact_total: 40
collections:
- collection_type: open
  name: Agnost AI Alerts API
  slug: open-agnost-ai-alerts-api
- collection_type: open
  name: Agnost AI Alerts API Keys API
  slug: open-agnost-ai-api-keys-api
- collection_type: open
  name: Agnost AI Alerts Auth API
  slug: open-agnost-ai-auth-api
- collection_type: open
  name: Agnost AI Alerts Billing API
  slug: open-agnost-ai-billing-api
- collection_type: open
  name: Agnost AI Alerts Classification API
  slug: open-agnost-ai-classification-api
- collection_type: open
  name: Agnost AI Alerts Connections API
  slug: open-agnost-ai-connections-api
- collection_type: open
  name: Agnost AI Alerts Conversations API
  slug: open-agnost-ai-conversations-api
- collection_type: open
  name: Agnost AI Alerts Dashboard API
  slug: open-agnost-ai-dashboard-api
- collection_type: open
  name: Agnost AI Alerts Onboarding API
  slug: open-agnost-ai-onboarding-api
- collection_type: open
  name: Agnost AI Alerts Organizations API
  slug: open-agnost-ai-organizations-api
- collection_type: open
  name: Agnost AI Alerts SDK API
  slug: open-agnost-ai-sdk-api
- collection_type: open
  name: Agnost AI Alerts Sentiments API
  slug: open-agnost-ai-sentiments-api
- collection_type: open
  name: Agnost AI Alerts SOPs API
  slug: open-agnost-ai-sops-api
- collection_type: open
  name: Agnost AI Alerts System API
  slug: open-agnost-ai-system-api
common:
- group: auth
  href: https://artifacts.apis.io/agnost-ai/security/agnost-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agnost-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/agnost-ai/plans/agnost-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agnost-ai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://agnost.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://agnost.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/agnost-ai/capabilities/agnost-ai-capability-edges.yml
  title: Agnost AI Business Capability Map
  type: CapabilityMap
  url: capabilities/agnost-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.agnost.ai/
- group: other
  href: https://artifacts.apis.io/agnost-ai/overlays/agnost-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agnost-ai-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agnost.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agnost.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agnost.ai/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agnost.ai/quickstart
- group: build
  title: ''
  type: SDKs
  url: https://docs.agnost.ai/sdks
- group: company
  title: ''
  type: Blog
  url: https://agnost.ai/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.agnost.ai/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agnostai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agnost.ai
- group: operate
  title: ''
  type: Support
  url: https://call.agnost.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://agnost.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.agnost.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agnost.ai/terms
- group: auth
  title: ''
  type: Compliance
  url: https://trust.agnost.ai
- group: agent
  title: Agnost MCP Server
  type: MCPServer
  url: https://mcp.agnost.ai/mcp
- group: build
  href: https://artifacts.apis.io/agnost-ai/packages/agnost-ai-packages.yml
  title: ''
  type: Packages
  url: packages/agnost-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/agnost-ai/packages/agnost-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/agnost-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/agnost-ai/mcp/agnost-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agnost-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agnost-ai/well-known/agnost-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agnost-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agnost-ai/llms/agnost-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agnost-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/agnost-ai/authentication/agnost-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agnost-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agnost-ai/scopes/agnost-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agnost-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/agnost-ai/conformance/agnost-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agnost-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/agnost-ai/errors/agnost-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agnost-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agnost-ai/lifecycle/agnost-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agnost-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agnost-ai/conventions/agnost-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agnost-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/agnost-ai/data-model/agnost-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agnost-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/agnost-ai/security/agnost-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agnost-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agnost-ai/security/agnost-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agnost-ai-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/agnost-ai/skills/agnost-ai-published.md
  title: Agnost AI integration skill (provider-published)
  type: AgentSkill
  url: skills/agnost-ai-published.md
- group: agent
  href: https://artifacts.apis.io/agnost-ai/skills/_index.yml
  title: Agnost AI agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/agnost-ai/terms/agnost-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agnost-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agnost-ai/compliance/agnost-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agnost-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/agnost-ai/eligibility/agnost-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agnost-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/agnost-ai/data-license/agnost-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agnost-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agnostai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agnostai/improvemyagent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agnostai/create-evals
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agnostai/ragecode
created: '2026-07-17'
description: Agnost AI is a production monitoring and product-analytics platform for teams building chat and voice AI agents. It continuously reads production agent conversations, MCP tool calls, and OpenTelemetry traces, clusters recurring intents, feature requests, frustration, and failure patterns, and catches agent failures that offline evals miss. It then turns the highest-impact patterns into reviewed fixes, including pull requests against prompts, tools, and agent harnesses. Agnost is OpenTelemetry-native, works with any LLM and framework, and ships SDKs for Python and TypeScript conversation tracking, MCP-server analytics (Python, TypeScript, Go), plus a hosted OAuth-protected MCP server for querying your dashboard from Claude Desktop, Cursor, and any MCP client. Founded in 2025 and part of Y Combinator's Summer 2026 (S26) batch.
finops:
- has_sources: true
  method: derived
  name: Agnost AI Finops
  primary_unit: events
  service_category: ''
  slug: agnost-ai-finops
  template: false
image: https://agnost.ai/logo.png
layout: provider
mcp_servers:
- description: Hosted, OAuth 2.1-protected MCP server (streamable-HTTP) for querying your Agnost dashboard from Claude Desktop, Cursor, and any MCP client.
  name: Agnost MCP Server
  slug: agnost-mcp-server
modified: '2026-10-06'
name: Agnost AI
nav: Providers
network: true
overview: 'Agnost AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Alerts API, API Keys API, Auth API, and 11 more. Tagged areas include Company, AI Agents, Agent Analytics, Observability, and OpenTelemetry.


  The Agnost AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Agnost AI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Agnost AI Plans Pricing
  plan_count: 4
  slug: agnost-ai-plans-pricing
- name: Agnost AI Price Estimates
  plan_count: 0
  slug: agnost-ai-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Agnost AI API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 10
  slug: agnost-ai-rules
scopes:
- name: Agnost AI Scopes
  scope_count: 1
  slug: agnost-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 17.9
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 55.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 59.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agnost-ai/agnost-ai-2026-07-25T195316.png
security:
- kind: authentication
  name: Agnost AI Authentication
  slug: agnost-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Agnost AI Domain Security
  slug: agnost-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Agnost AI Trust Center
  slug: agnost-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Capture an agent conversation into Agnost
  slug: agnost-ai-capture-conversation
  url: https://artifacts.apis.io/agnost-ai/skills/agnost-ai-capture-conversation.md
- name: agnost-ai
  slug: agnost-ai-published
  url: https://artifacts.apis.io/agnost-ai/skills/agnost-ai-published.md
- name: Triage agent failures in Agnost
  slug: agnost-ai-triage-failures
  url: https://artifacts.apis.io/agnost-ai/skills/agnost-ai-triage-failures.md
slug: agnost-ai
tags:
- Company
- AI Agents
- Agent Analytics
- Observability
- OpenTelemetry
- MCP
- Conversational AI
- Monitoring
- Developer Tools
- Analytics
website: https://www.agnost.ai/
---
