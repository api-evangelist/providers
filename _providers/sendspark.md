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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Sendspark Agentic Access
  operation_count: 23
  slug: sendspark-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api-gw.sendspark.com
  baseurl_source: declared
  description: The DVM Bundles API from Sendspark — 3 operation(s) for dvm bundles.
  name: Sendspark DVM Bundles API
  phrasing_intents:
  - id: getDvmBundles
    intent: List DVM minute bundles
    question: Which DVM minute bundles are available on my plan?
  - id: cancelDvmBundle
    intent: Cancel a recurring DVM bundle
    question: Can I cancel my recurring DVM bundle before the end of the billing period?
  - id: updateDvmBundle
    intent: Add minutes to a custom DVM bundle
    question: Can I add more minutes to an existing custom DVM bundle?
  phrasing_ops: 3
  slug: sendspark-dvm-bundles-api
- baseURL: https://api-gw.sendspark.com
  baseurl_source: declared
  description: The Dynamics Campaign API from Sendspark — 12 operation(s) for dynamics campaign.
  name: Sendspark Dynamics Campaign API
  phrasing_intents:
  - id: getDynamicsList
    intent: List dynamic video campaigns
    question: Which dynamic video campaigns exist in my workspace?
  - id: postDynamics
    intent: Create a Dynamics campaign (v1)
    question: How do I create a Dynamics campaign with the v1 API?
  - id: getWorkspaceDynamics
    intent: Get a dynamic campaign
    question: What are the settings of one dynamic video campaign?
  - id: getDynamicsSettings
    intent: Get dynamic campaign settings
    question: What settings govern dynamic video campaigns in my workspace?
  - id: getProspectDynamicsVideos
    intent: Get a prospect's dynamic video
    question: How do I fetch the dynamic video a prospect received?
  - id: postDynamicsV2
    intent: Create a Dynamics campaign for the by-steps UI
    question: Can I create a Dynamics campaign that shows up in the by-steps email builder?
  - id: postDynamicsVideoBulk
    intent: Generate videos for a v2 campaign
    question: How do I generate videos for a dynamic campaign using the v2 endpoint?
  - id: postV1WorkspacesWorkspaceidDynamicsDynamicidBulk
    intent: Generate videos for a Dynamics campaign
    question: How do I generate personalized videos for each contact on a Dynamics campaign?
  phrasing_ops: 13
  slug: sendspark-dynamics-campaign-api
- baseURL: https://api-gw.sendspark.com
  baseurl_source: declared
  description: The Webhook API from Sendspark — 2 operation(s) for webhook.
  name: Sendspark Webhook API
  phrasing_intents:
  - id: getWebhookListByWorkspaceId
    intent: List webhooks in a workspace
    question: Which webhooks are registered in my workspace?
  - id: postCreateWebhook
    intent: Create a webhook
    question: How do I send a webhook to my own URL when a deal is won?
  - id: getWebhookById
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: deleteWebhookById
    intent: Delete a webhook
    question: How do I stop a webhook from firing by deleting it?
  - id: patchModifyWebhook
    intent: Update a webhook
    question: Can I change the URL or events of an existing webhook?
  phrasing_ops: 5
  slug: sendspark-webhook-api
- baseURL: https://api-gw.sendspark.com
  baseurl_source: declared
  description: The Workspace API from Sendspark — 2 operation(s) for workspace.
  name: Sendspark Workspace API
  phrasing_intents:
  - id: getWorkspaces
    intent: List the workspaces I can access
    question: Which workspace IDs can I send emails from?
  - id: getWorkspaceByApiKey
    intent: Look up a workspace by API key
    question: How do I find the workspace ID for an API key?
  phrasing_ops: 2
  slug: sendspark-workspace-api
artifact_total: 23
asyncapis:
- description: Outbound webhook event surface derived from the Sendspark REST API webhook management operations and the documented WebhookVideoEventsSchema. Subscribers are registered per workspace via POST /v1/work
  name: Sendspark Webhooks
  slug: sendspark-webhooks-asyncapi
collections:
- collection_type: open
  name: Sendspark DVM Bundles API
  slug: open-sendspark-dvm-bundles-api
- collection_type: open
  name: Sendspark DVM Bundles Dynamics Campaign API
  slug: open-sendspark-dynamics-campaign-api
- collection_type: open
  name: Sendspark DVM Bundles Webhook API
  slug: open-sendspark-webhook-api
- collection_type: open
  name: Sendspark DVM Bundles Workspace API
  slug: open-sendspark-workspace-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.sendspark.com/rss.xml
- group: other
  href: https://artifacts.apis.io/sendspark/capabilities/sendspark-capability-edges.yml
  title: Sendspark Business Capability Map
  type: CapabilityMap
  url: capabilities/sendspark-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sendspark/overlays/sendspark-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendspark-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sendspark/agentic-access/sendspark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendspark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sendspark/authentication/sendspark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendspark-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendspark/conventions/sendspark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendspark-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendspark/errors/sendspark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendspark-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendspark/data-model/sendspark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendspark-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendspark/conformance/sendspark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendspark-conformance.yml
- group: design
  href: https://artifacts.apis.io/sendspark/lifecycle/sendspark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendspark-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendspark.com
- group: docs
  href: https://artifacts.apis.io/sendspark/asyncapi/sendspark-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sendspark-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sendspark/asyncapi/sendspark-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendspark-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/sendspark/mcp/sendspark-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendspark-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendspark/skills/sendspark-manage-webhooks.md
  title: ''
  type: AgentSkill
  url: skills/sendspark-manage-webhooks.md
- group: agent
  href: https://artifacts.apis.io/sendspark/skills/sendspark-launch-dynamic-campaign.md
  title: ''
  type: AgentSkill
  url: skills/sendspark-launch-dynamic-campaign.md
- group: agent
  href: https://artifacts.apis.io/sendspark/well-known/sendspark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendspark-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sendspark/llms/sendspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendspark-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendspark/security/sendspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendspark-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.sendspark.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.sendspark.com
- group: docs
  title: ''
  type: APIReference
  url: https://help.sendspark.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sendspark.com/getting-started-guide-record-a-video
- group: operate
  title: ''
  type: Support
  url: https://help.sendspark.com
- group: company
  title: ''
  type: Blog
  url: https://blog.sendspark.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendspark
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendspark.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sendspark.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendspark.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendspark.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.sendspark.com/integrations
- group: company
  title: ''
  type: Website
  url: https://sendspark.com
- group: other
  href: https://artifacts.apis.io/sendspark/a2a/sendspark-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sendspark-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sendspark/skills/sendspark-published-skill.md
  title: ''
  type: AgentSkill
  url: skills/sendspark-published-skill.md
- group: build
  href: https://artifacts.apis.io/sendspark/mcp/sendspark-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sendspark-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/sendspark/packages/sendspark-packages.yml
  title: ''
  type: Packages
  url: packages/sendspark-packages.yml
- group: auth
  href: https://artifacts.apis.io/sendspark/scopes/sendspark-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sendspark-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/sendspark/plans/sendspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendspark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sendspark/rate-limits/sendspark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendspark-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sendspark/security/sendspark-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sendspark-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/sendspark/terms/sendspark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendspark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendspark/privacy/sendspark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendspark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendspark/compliance/sendspark-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sendspark-compliance.yml
- group: other
  href: https://artifacts.apis.io/sendspark/eligibility/sendspark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendspark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendspark/ai-preferences/sendspark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendspark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendspark/data-license/sendspark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendspark-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sendspark.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Sendspark is a video messaging and AI-personalized video platform for sales and marketing teams. Users record a single video and use AI voice cloning, lip sync, merge tags, and dynamic thumbnails to personalize it to each prospect at scale, delivered through custom landing pages with embedded booking calendars and call-to-action buttons. Sendspark ships a Chrome extension and desktop recorder, 60+ CRM/email/automation integrations (HubSpot, Salesforce, Salesloft, Clay, Zapier, Make), a public REST API for Dynamic Video campaigns, prospects, DVM bundles, and outbound webhooks, and a hosted read-only MCP server for AI assistants. It was surfaced as a portfolio company of 500 Global.
finops:
- has_sources: true
  method: derived
  name: Sendspark Finops
  primary_unit: subscription
  service_category: ''
  slug: sendspark-finops
  template: false
image: https://www.sendspark.com/hubfs/favicon-96x96.png
layout: provider
mcp_servers:
- description: Remote MCP server at apiv2.sendspark.com over HTTP; 6 tools listed.
  name: Sendspark MCP Server
  slug: sendspark
modified: '2026-10-06'
name: Sendspark
nav: Providers
network: true
overview: 'Sendspark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including DVM Bundles API, Dynamics Campaign API, Webhook API, and 1 more. Tagged areas include Company, Video, Sales, Marketing, and Personalization.


  The Sendspark catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sendspark''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Sendspark Plans Pricing
  plan_count: 6
  slug: sendspark-plans-pricing
- name: Sendspark Price Estimates
  plan_count: 0
  slug: sendspark-price-estimates
random_paper: 11
rate_limits:
- limit_count: 6
  name: Sendspark Rate Limits
  slug: sendspark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sendspark API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: sendspark-rules
scopes:
- name: Sendspark Scopes
  scope_count: 4
  slug: sendspark-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode/refreshToken
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.27
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 60.9
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendspark/sendspark-2026-08-17T081802.png
security:
- kind: authentication
  name: Sendspark Authentication
  slug: sendspark-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Sendspark Domain Security
  slug: sendspark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sendspark Trust Center
  slug: sendspark-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Launch a Sendspark dynamic video campaign and track a prospect
  slug: sendspark-launch-dynamic-campaign
  url: https://artifacts.apis.io/sendspark/skills/sendspark-launch-dynamic-campaign.md
- name: Subscribe to Sendspark video events via webhooks
  slug: sendspark-manage-webhooks
  url: https://artifacts.apis.io/sendspark/skills/sendspark-manage-webhooks.md
- name: Sendspark
  slug: sendspark-published-skill
  url: https://artifacts.apis.io/sendspark/skills/sendspark-published-skill.md
slug: sendspark
tags:
- Company
- Video
- Sales
- Marketing
- Personalization
- Artificial Intelligence
- Video Messaging
- Webhook
- MCP
- A2A
website: https://sendspark.com
---
