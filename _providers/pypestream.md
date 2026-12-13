---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-12'
api_count: 7
apis:
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Actions API from Pypestream — 2 operation(s) for actions.
  name: Pypestream Actions API
  slug: pypestream-actions-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: Advanced SDK features
  name: Pypestream Advanced API
  slug: pypestream-advanced-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: The Agent API from Pypestream — 2 operation(s) for agent.
  name: Pypestream Agent API
  slug: pypestream-agent-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Annotations API from Pypestream — 2 operation(s) for annotations.
  name: Pypestream Annotations API
  slug: pypestream-annotations-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Batch Exports API from Pypestream — 7 operation(s) for batch exports.
  name: Pypestream Batch Exports API
  slug: pypestream-batch-exports-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Cohorts API from Pypestream — 3 operation(s) for cohorts.
  name: Pypestream Cohorts API
  slug: pypestream-cohorts-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: SDK configuration methods
  name: Pypestream Configuration API
  slug: pypestream-configuration-api
- baseURL: http://middleware.pypestream.com
  baseurl_source: contract
  description: Use the Conversation API after the escalate request
  name: Pypestream Conversations API
  slug: pypestream-conversations-api-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Dashboards API from Pypestream — 2 operation(s) for dashboards.
  name: Pypestream Dashboards API
  slug: pypestream-dashboards-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Datasets API from Pypestream — 2 operation(s) for datasets.
  name: Pypestream Datasets API
  slug: pypestream-datasets-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: Control chat visibility
  name: Pypestream Display Control API
  slug: pypestream-display-control-api
- baseURL: https://engagement-api.pypestream.com
  baseurl_source: contract
  description: API to be consumed by the 3rd party apps.
  name: Pypestream Endpoints API
  slug: pypestream-endpoints-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Event Definitions API from Pypestream — 2 operation(s) for event definitions.
  name: Pypestream Event Definitions API
  slug: pypestream-event-definitions-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: Register event callbacks
  name: Pypestream Event Handlers API
  slug: pypestream-event-handlers-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Events API from Pypestream — 2 operation(s) for events.
  name: Pypestream Events API
  slug: pypestream-events-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Insights API from Pypestream — 7 operation(s) for insights.
  name: Pypestream Insights API
  slug: pypestream-insights-api
- baseURL: http://middleware.pypestream.com
  baseurl_source: contract
  description: (NEW) Enhanced version of the previous Settings API
  name: Pypestream Integrations API
  slug: pypestream-integrations-api-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The KPIs API from Pypestream — 2 operation(s) for kpis.
  name: Pypestream KP Is API
  slug: pypestream-kpis-api
- baseURL: https://api.pypestream.com/v3
  baseurl_source: contract
  description: SDK lifecycle management
  name: Pypestream Lifecycle API
  slug: pypestream-lifecycle-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: The Metadata API from Pypestream — 2 operation(s) for metadata.
  name: Pypestream Metadata API
  slug: pypestream-metadata-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Organization API from Pypestream — 2 operation(s) for organization.
  name: Pypestream Organization API
  slug: pypestream-organization-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Persons API from Pypestream — 2 operation(s) for persons.
  name: Pypestream Persons API
  slug: pypestream-persons-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Projects API from Pypestream — 2 operation(s) for projects.
  name: Pypestream Projects API
  slug: pypestream-projects-api
- baseURL: https://analytics.pypestream.com
  baseurl_source: contract
  description: The Property Definitions API from Pypestream — 2 operation(s) for property definitions.
  name: Pypestream Property Definitions API
  slug: pypestream-property-definitions-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: (DEPRECATED) Please use the new Integrations API
  name: Pypestream Settings API
  slug: pypestream-settings-api-api
- baseURL: http://middleware.pypestream.com
  baseurl_source: contract
  description: The Settings API from Pypestream — 1 operation(s) for settings.
  name: Pypestream Settings API
  slug: pypestream-settings-api
- baseURL: https://reporting.pypestream.com/api/v2/
  baseurl_source: declared
  description: The Transcript API from Pypestream — 2 operation(s) for transcript.
  name: Pypestream Transcript API
  slug: pypestream-transcript-api
artifact_total: 42
asyncapis:
- description: ''
  name: Pypestream Contact Center Webhooks
  slug: pypestream-contact-center-webhooks
- description: Bidirectional event stream backing the Pypestream Engagement API. The client creates an anonymous user, opens a WebSocket, joins the chat channel `chat:{CHAT_ID}`, starts the engagement over REST, and
  name: Pypestream Engagement API WebSocket
  slug: pypestream-engagement-api-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/pypestream/capabilities/pypestream-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pypestream-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-reporting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-reporting-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-contact-center-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-contact-center-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-middleware-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-middleware-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-engagement-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-engagement-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypestream/overlays/pypestream-analytics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypestream-analytics-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.pypestream.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pypestream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pypestream.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pypestream.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.pypestream.com/reference/overview
- group: auth
  href: https://artifacts.apis.io/pypestream/authentication/pypestream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pypestream-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://support.pypestream.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pypestream.ai/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pypestream
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pypestream.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pypestream.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://platform.pypestream.com/
- group: agent
  href: https://artifacts.apis.io/pypestream/llms/pypestream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pypestream-llms.txt
- group: agent
  href: https://artifacts.apis.io/pypestream/mcp/pypestream-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pypestream-mcp.yml
- group: build
  href: https://artifacts.apis.io/pypestream/mcp/pypestream-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pypestream-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/pypestream/packages/pypestream-packages.yml
  title: ''
  type: Packages
  url: packages/pypestream-packages.yml
- group: build
  href: https://artifacts.apis.io/pypestream/packages/pypestream-packages.yml
  title: ''
  type: SDKs
  url: packages/pypestream-packages.yml
- group: design
  href: https://artifacts.apis.io/pypestream/components/pypestream-components.yml
  title: ''
  type: Components
  url: components/pypestream-components.yml
- group: agent
  href: https://artifacts.apis.io/pypestream/well-known/pypestream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pypestream-well-known.yml
- group: design
  href: https://artifacts.apis.io/pypestream/conformance/pypestream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pypestream-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pypestream/security/pypestream-trust-center.yml
  title: ''
  type: Compliance
  url: security/pypestream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pypestream/security/pypestream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pypestream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pypestream/security/pypestream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pypestream-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pypestream/errors/pypestream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pypestream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pypestream/lifecycle/pypestream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pypestream-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pypestream/conventions/pypestream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pypestream-conventions.yml
- group: start
  href: https://artifacts.apis.io/pypestream/sandbox/pypestream-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pypestream-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pypestream/data-model/pypestream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pypestream-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pypestream/rate-limits/pypestream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pypestream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pypestream/plans/pypestream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pypestream-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pypestream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pypestream/privacy/pypestream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pypestream-privacy-policy.yml
created: '2026-08-26'
description: Pypestream is a New York based enterprise conversational and agentic AI company, founded in 2015, whose platform deploys voice and chat AI agents ("Pypes" and microapps) into Fortune 500 contact centers across insurance, health insurance, telecom and travel. Pypestream publishes a self-serve developer portal at developers.pypestream.com carrying six distinct OpenAPI-described surfaces -- a Reporting API for conversation and agent data, a Contact Center API and Middleware API for live agent escalation, an Engagement API with a Phoenix Channels WebSocket event stream for embedding chat in any channel, an Analytics API for product analytics and warehouse batch exports, and an OpenAPI-documented client-side JavaScript SDK for embedding the chat widget.
finops:
- has_sources: true
  method: derived
  name: Pypestream Finops
  primary_unit: ''
  service_category: ''
  slug: pypestream-finops
  template: true
image: https://www.pypestream.ai/pypestream-logo-black.webp
layout: provider
mcp_servers:
- description: Remote MCP server at developers.pypestream.com.
  name: Pypestream Documentation MCP Server
  slug: pypestream-documentation-mcp-server
modified: '2026-08-26'
name: Pypestream
nav: Providers
network: true
overview: 'Pypestream publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Actions API, Advanced API, Agent API, and 24 more. Tagged areas include Company, Conversational AI, AI Agents, Contact Center, and Customer Service.


  The Pypestream catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Pypestream''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: Pypestream Plans Pricing
  plan_count: 0
  slug: pypestream-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Pypestream Rate Limits
  slug: pypestream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Pypestream API Rules
  rule_count: 55
  severity_counts:
    error: 37
    hint: 0
    info: 7
    warn: 11
  slug: pypestream-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 17.9
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.44
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    conformance: derived
    contracts:
      callable: 96.3
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pypestream/pypestream-2026-09-02T152407.png
security:
- kind: authentication
  name: Pypestream Authentication
  slug: pypestream-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Pypestream Domain Security
  slug: pypestream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pypestream Vulnerability Disclosure
  slug: pypestream-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Pypestream Trust Center
  slug: pypestream-trust-center
  summary_line: read_from_source, claims, note
skill_count: 4
skills:
- name: pypestream-embed-and-run-a-chat
  slug: pypestream-embed-and-run-a-chat
- name: pypestream-escalate-to-a-live-agent
  slug: pypestream-escalate-to-a-live-agent
- name: pypestream-export-analytics-to-a-warehouse
  slug: pypestream-export-analytics-to-a-warehouse
- name: pypestream-pull-conversation-and-agent-reporting
  slug: pypestream-pull-conversation-and-agent-reporting
slug: pypestream
tags:
- Company
- Conversational AI
- AI Agents
- Contact Center
- Customer Service
- Customer Engagement
- Chatbots
- Voice AI
- Messaging
- Analytics
- Enterprise Software
- Real-Time
website: https://www.pypestream.ai/
---
