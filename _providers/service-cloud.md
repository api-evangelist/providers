---
access_model:
  confidence: high
  label: Paid with free developer tier
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://www.salesforce.com/service/pricing/
  - https://developer.salesforce.com/signup
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: full
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Salesforce Service Cloud APIs Agentic Access
  operation_count: 5
  slug: service-cloud-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- description: 'Core REST API for Service Cloud operations: sObject CRUD over Case, CaseComment, EmailMessage, Knowledge articles and every other standard and custom object, plus SOQL query, SOSL search and composite'
  name: Service Cloud REST API
  slug: service-cloud-rest-api
- description: The Case object and its children — CaseComment, CaseHistory, EmailMessage — worked through the sObjects REST resources. Assignment-rule behaviour on create and update is controlled by the Sforce-Auto-
  name: Service Cloud Case Management API
  slug: service-cloud-case-management-api
- description: Knowledge article management — article versions, categories, publishing states and the knowledgeManagement REST resources used to surface self-service content.
  name: Service Cloud Knowledge API
  slug: service-cloud-knowledge-api
- description: Omni-channel presence, work assignment and routing, exposed through the connect/omnichannel REST resources and the ServiceChannel / PendingServiceRouting objects.
  name: Service Cloud Omni-Channel API
  slug: service-cloud-omni-channel-api
- description: Real-time chat with customers over the Live Agent REST surface. Superseded for new builds by Messaging for In-App and Web, which authenticates with the scrt_api OAuth scope.
  name: Service Cloud Live Agent API
  slug: service-cloud-live-agent-api
- description: The gRPC event API. Publish and subscribe to platform events and Change Data Capture events (including /data/CaseChangeEvent) with Avro-encoded payloads and replay-tracked subscriptions. Six RPCs on t
  name: Service Cloud Pub/Sub API
  slug: service-cloud-pubsub-api
- description: CometD/Bayeux long-polling surface for PushTopic, generic streaming and platform event subscriptions. The legacy transport; new integrations should use the Pub/Sub API.
  name: Service Cloud Streaming API
  slug: service-cloud-streaming-api
- description: Open CTI — the JavaScript API that connects a telephony system's softphone to the Service Cloud console, plus the Voice/contact-centre surfaces built on it.
  name: Service Cloud CTI API
  slug: service-cloud-cti-api
- description: Generally available remote Model Context Protocol servers that expose the Salesforce sObject layer to AI agents over OAuth. Four least-privilege SObject servers (all, reads, mutations, deletes) plus D
  name: Salesforce Hosted MCP Servers
  slug: salesforce-hosted-mcp-servers
- baseURL: https://runtime-api-na-west.prod.chatbots.sfdc.sh
  baseurl_source: declared
  description: The bot API from Salesforce Service Cloud APIs — 3 operation(s) for bot.
  name: Salesforce Service Cloud APIs Bot API
  phrasing_intents:
  - id: startSession
    intent: Start a conversation with an Einstein Bot
    question: How do I open a new chat session with an Einstein Bot from my own app?
  - id: continueSession
    intent: Send a message in an active bot session
    question: How do I send the customer's next reply to a bot conversation that's already running?
  - id: endSession
    intent: End an active bot session
    question: How do I close out a bot conversation when the customer leaves?
  phrasing_ops: 3
  slug: service-cloud-bot-api
- baseURL: https://runtime-api-na-west.prod.chatbots.sfdc.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The health API from Salesforce Service Cloud APIs — 1 operation(s) for health.
  name: Salesforce Service Cloud APIs Health API
  phrasing_intents:
  - id: checkHealthStatus
    intent: Check whether the bots service is up
    question: Is the Einstein Bots API up or down right now?
  phrasing_ops: 1
  slug: service-cloud-health-api
- baseURL: https://runtime-api-na-west.prod.chatbots.sfdc.sh
  baseurl_source: declared
  conformant_ops: 0
  description: The versions API from Salesforce Service Cloud APIs — 1 operation(s) for versions.
  name: Salesforce Service Cloud APIs Versions API
  phrasing_intents:
  - id: getAPIVersions
    intent: List supported bots API versions
    question: Which versions of the Einstein Bots API are currently supported?
  phrasing_ops: 1
  slug: service-cloud-versions-api
- description: SOAP-based API for enterprise integration and complex service cloud operations.
  name: Salesforce Service Cloud SOAP API
  slug: salesforce-service-cloud-soap-api
- description: API for managing knowledge base articles and content.
  name: Knowledge API
  slug: knowledge-api
- description: API for building and managing AI-powered chatbots for customer service.
  name: Einstein Bot API
  slug: einstein-bot-api
- description: API for managing omni-channel routing, agent presence, and work distribution across multiple service channels including chat, messaging, email, and voice.
  name: Omni-Channel API
  slug: omni-channel-api
- description: REST API for integrating telephony systems with Service Cloud Voice, enabling programmatic management of voice calls, call recording, and real-time transcription within the service console.
  name: Service Cloud Voice Telephony Integration API
  slug: service-cloud-voice-telephony-integration-api
- description: Developer API for connecting third-party telephony systems to Service Cloud Voice, including the Connector API for passing information between contact center platforms and Salesforce.
  name: Service Cloud Voice for Partner Telephony API
  slug: service-cloud-voice-for-partner-telephony-api
- description: REST API for building and deploying AI-powered service agents using Agentforce, enabling headless agent interactions, session management, and seamless escalation from AI agents to human service repres
  name: Agentforce Service Agent API
  slug: agentforce-service-agent-api
artifact_total: 37
asyncapis:
- description: ''
  name: Service Cloud Event Surface
  slug: service-cloud-event-surface
common:
- group: agent
  href: https://artifacts.apis.io/service-cloud/agentic-access/service-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/service-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/rules/service-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/service-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/json-ld/service-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/service-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/service-cloud/vocabulary/service-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/service-cloud-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/service-cloud/hosts/service-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/service-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/service-cloud/integrations/service-cloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/service-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/service-cloud/vendors/service-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/service-cloud-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: commercial
  title: CC0-1.0
  type: License
  url: https://github.com/forcedotcom/pub-sub-api/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/service-cloud/capabilities/service-cloud-capability-edges.yml
  title: Salesforce Service Cloud APIs Business Capability Map
  type: CapabilityMap
  url: capabilities/service-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/service-cloud/skills/service-cloud-einstein-bot-session.md
  title: ''
  type: AgentSkill
  url: skills/service-cloud-einstein-bot-session.md
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/service/
- group: start
  title: ''
  type: Portal
  url: https://developer.salesforce.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/resources_list.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_what_is_rest_api.htm
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/
- group: company
  title: ''
  type: Blog
  url: https://www.salesforce.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forcedotcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/salesforce-for-service
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/salesforce-developers/salesforce-developers/overview
- group: start
  title: ''
  type: SignUp
  url: https://www.salesforce.com/products/free-trial/developer/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/service/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: auth
  href: https://artifacts.apis.io/service-cloud/authentication/service-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/service-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/service-cloud/scopes/service-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/service-cloud-scopes.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/conventions/service-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/service-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/conventions/service-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/service-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/errors/service-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/service-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/lifecycle/service-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/service-cloud-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: operate
  href: https://artifacts.apis.io/service-cloud/lifecycle/service-cloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/service-cloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/service-cloud/changelog/service-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/service-cloud-changelog.yml
- group: operate
  href: https://artifacts.apis.io/service-cloud/rate-limits/service-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/service-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/service-cloud/plans/service-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/service-cloud-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/service-cloud/finops/service-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/service-cloud-finops.yml
- group: build
  href: https://artifacts.apis.io/service-cloud/packages/service-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/service-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/service-cloud/packages/service-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/service-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/service-cloud/cli/service-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/service-cloud-cli.yml
- group: start
  href: https://artifacts.apis.io/service-cloud/sandbox/service-cloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/service-cloud-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/service-cloud/mcp/service-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/service-cloud-mcp.yml
- group: build
  href: https://artifacts.apis.io/service-cloud/mcp/service-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/service-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/service-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/service-cloud/llms/service-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/service-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/service-cloud/grpc/service-cloud-pubsub-api.proto
  title: ''
  type: Protobuf
  url: grpc/service-cloud-pubsub-api.proto
- group: design
  href: https://artifacts.apis.io/service-cloud/asyncapi/service-cloud-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/service-cloud-event-surface.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/data-model/service-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/service-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/service-cloud/conformance/service-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/service-cloud-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.salesforce.com/
- group: auth
  href: https://artifacts.apis.io/service-cloud/security/service-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/service-cloud-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://trust.salesforce.com/
- group: auth
  title: ''
  type: Security
  url: https://www.salesforce.com/company/disclosure/
- group: auth
  href: https://artifacts.apis.io/service-cloud/security/service-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/service-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/service-cloud/security/service-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/service-cloud-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/service-cloud/well-known/service-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/service-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/service-cloud/overlays/service-cloud-einstein-bots-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/service-cloud-einstein-bots-overlay.yaml
- group: other
  href: https://artifacts.apis.io/service-cloud/privacy/service-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/service-cloud-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/service-cloud/data-license/service-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/service-cloud-data-license.yml
created: '2024-01-15'
description: 'Salesforce Service Cloud is the customer-service and contact-centre product on the Salesforce Platform, and its API surface is the Salesforce Platform API applied to service objects — Case, CaseComment, Knowledge articles, LiveChatTranscript, MessagingSession, entitlements and omni-channel routing — reached through the REST, SOAP, Bulk and Composite APIs. Alongside that record layer Salesforce ships purpose-built runtimes with their own contracts: an OpenAPI 3.0 document for the Einstein Bots Runtime API, a gRPC/protobuf contract for the Pub/Sub event API, a CometD Streaming API, and generally available hosted MCP servers that expose the sObject layer to AI agents over OAuth. There is no single global API host — every call is made against the customer''s own org at the instance_url returned with the OAuth token, on API version 67.0 (Summer ''26). Authentication is OAuth 2.0 only; Salesforce issues no API keys.'
finops:
- has_sources: true
  method: derived
  name: Salesforce Service Cloud APIs Finops
  primary_unit: user
  service_category: ''
  slug: service-cloud-finops
  template: false
image: https://wp.sfdcdigital.com/en-us/wp-content/uploads/sites/4/2024/11/logo-salesforce.svg
json_schemas:
- name: ChatMessageEnvelope
  property_count: 2
  slug: service-cloud-chat-message-envelope
- name: InitMessageEnvelope
  property_count: 7
  slug: service-cloud-init-message-envelope
jsonld:
- class_count: 39
  name: Service Cloud Context
  property_count: 50
  slug: service-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.salesforce.com requiring OAuth.
  name: Salesforce Hosted MCP Servers + Salesforce DX MCP Server
  slug: salesforce-hosted-mcp-servers-salesforce-dx-mcp-server
modified: '2026-09-16'
name: Salesforce Service Cloud APIs
nav: Providers
network: true
overview: 'Salesforce Service Cloud APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Bot API, Health API, Versions API, and 16 more. Tagged areas include Cloud, CRM, Customer Service, Enterprise, and Salesforce.


  The Salesforce Service Cloud APIs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Salesforce Service Cloud APIs'' developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 54 more developer resources.'
plans:
- name: Salesforce Service Cloud APIs Plans Pricing
  plan_count: 7
  slug: service-cloud-plans-pricing
- name: Salesforce Service Cloud APIs Price Estimates
  plan_count: 0
  slug: service-cloud-price-estimates
random_paper: 13
rate_limits:
- limit_count: 6
  name: Salesforce Service Cloud APIs Rate Limits
  slug: service-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Salesforce Service Cloud APIs API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: service-cloud-rules
scopes:
- name: Salesforce Service Cloud APIs Scopes
  scope_count: 36
  slug: service-cloud-scopes
  summary_line: 36 scopes · authorizationCode/implicit
score:
  band: exemplar
  composite: 75.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.03
  coverage:
    artifact_dirs: 44
    catalog_earned: 79.8
    catalog_earned_first_party: 24.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 83.1
    discoverability: 61.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/service-cloud/service-cloud-2026-06-20T193724.png
security:
- kind: authentication
  name: Salesforce Service Cloud APIs Authentication
  slug: service-cloud-authentication
  summary_line: oauth2/openIdConnect/http-bearer · 4 schemes
- kind: domain-security
  name: Salesforce Service Cloud APIs Domain Security
  slug: service-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Salesforce Service Cloud APIs Vulnerability Disclosure
  slug: service-cloud-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Salesforce Service Cloud APIs Trust Center
  slug: service-cloud-trust-center
  summary_line: IRAP, PCI DSS, ACSC Essential 8, ENS
skill_count: 2
skills:
- name: service-cloud-case-triage-via-mcp
  slug: service-cloud-case-triage-via-mcp
  url: https://artifacts.apis.io/service-cloud/skills/service-cloud-case-triage-via-mcp.md
- name: service-cloud-einstein-bot-session
  slug: service-cloud-einstein-bot-session
  url: https://artifacts.apis.io/service-cloud/skills/service-cloud-einstein-bot-session.md
slug: service-cloud
tags:
- Cloud
- CRM
- Customer Service
- Enterprise
- Salesforce
- Support
website: https://www.salesforce.com/service/
---
