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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 31
  human_in_the_loop: 5
  name: Celonis Agentic Access
  operation_count: 78
  slug: celonis-agentic-access
  summary_line: 78 operations · 31 acting · 5 human-in-the-loop
api_count: 7
apis:
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Agents - Conversation API from Celonis — 1 operation(s) for agents - conversation.
  name: Celonis Agents - Conversation API
  slug: celonis-agents-conversation-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: 'The Beta: OData Protocol API from Celonis — 3 operation(s) for beta: odata protocol.'
  name: 'Celonis Beta: OData Protocol API'
  slug: celonis-beta-odata-protocol-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: 'The Beta: Semantics for 3P AI Agents API from Celonis — 4 operation(s) for beta: semantics for 3p ai agents.'
  name: 'Celonis Beta: Semantics for 3P AI Agents API'
  slug: celonis-beta-semantics-for-3p-ai-agents-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Data API from Celonis — 2 operation(s) for data.
  name: Celonis Data API
  slug: celonis-data-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Job Execution API is used to trigger, stop, and track job executions.
  name: Celonis Job Execution API
  slug: celonis-job-execution-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Job Execution Group API retrieves job execution groups.
  name: Celonis Job Execution Group API
  slug: celonis-job-execution-group-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: Allows you to query the Login History for a team and export it for use with external monitoring tools to capture and monitor platform login events.
  name: Celonis Login History API
  slug: celonis-login-history-api-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: Allows you to query and export a list of all members assigned to a Celonis Platform team.
  name: Celonis Members API
  slug: celonis-members-api-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Notebook API is used to create, read, update, and delete notebooks.
  name: Celonis Notebook API
  slug: celonis-notebook-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Notebook Executions API is used to trigger, stop, and track notebook executions.
  name: Celonis Notebook Execution API
  slug: celonis-notebook-execution-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Notebook Resources API configures notebook resource such as CPU, memory, storage, and gpu.
  name: Celonis Notebook Resources API
  slug: celonis-notebook-resources-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: OpenAPI endpoints for calling tools configured in the Agent Tools (MCP) Asset.
  name: Celonis OpenAPI Tool Calling API
  slug: celonis-openapi-tool-calling-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: Export all permissions for the team as a JSON file.
  name: Celonis Permissions Export API
  slug: celonis-permissions-export-api-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Schedule API is used to create, read, update, and delete schedules.
  name: Celonis Schedule API
  slug: celonis-schedule-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Schema API from Celonis — 6 operation(s) for schema.
  name: Celonis Schema API
  slug: celonis-schema-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Subscriptions API from Celonis — 8 operation(s) for subscriptions.
  name: Celonis Subscriptions API
  slug: celonis-subscriptions-api
- baseURL: https://{team_domain}.{realm}.celonis.cloud
  baseurl_source: declared
  description: The Triggers API from Celonis — 2 operation(s) for triggers.
  name: Celonis Triggers API
  slug: celonis-triggers-api
artifact_total: 61
asyncapis:
- description: ''
  name: Celonis Subscription Webhooks
  slug: celonis-subscription-webhooks
collections:
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation API
  slug: postman-celonis-agents-conversation-api
- collection_type: postman
  name: 'OpenAPI Specification Agents - Conversation Beta: OData Protocol API'
  slug: postman-celonis-beta-odata-protocol-api
- collection_type: postman
  name: 'OpenAPI Specification Agents - Conversation Beta: Semantics for 3P AI Agents API'
  slug: postman-celonis-beta-semantics-for-3p-ai-agents-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Data API
  slug: postman-celonis-data-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Job Execution API
  slug: postman-celonis-job-execution-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Job Execution Group API
  slug: postman-celonis-job-execution-group-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Login History API API
  slug: postman-celonis-login-history-api-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Members API API
  slug: postman-celonis-members-api-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Notebook API
  slug: postman-celonis-notebook-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Notebook Execution API
  slug: postman-celonis-notebook-execution-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Notebook Resources API
  slug: postman-celonis-notebook-resources-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation OpenAPI Tool Calling API
  slug: postman-celonis-openapi-tool-calling-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Permissions Export API API
  slug: postman-celonis-permissions-export-api-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Schedule API
  slug: postman-celonis-schedule-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Schema API
  slug: postman-celonis-schema-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Subscriptions API
  slug: postman-celonis-subscriptions-api
- collection_type: postman
  name: OpenAPI Specification Agents - Conversation Triggers API
  slug: postman-celonis-triggers-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation API
  slug: open-celonis-agents-conversation-api
- collection_type: open
  name: 'OpenAPI Specification Agents - Conversation Beta: OData Protocol API'
  slug: open-celonis-beta-odata-protocol-api
- collection_type: open
  name: 'OpenAPI Specification Agents - Conversation Beta: Semantics for 3P AI Agents API'
  slug: open-celonis-beta-semantics-for-3p-ai-agents-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Data API
  slug: open-celonis-data-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Job Execution API
  slug: open-celonis-job-execution-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Job Execution Group API
  slug: open-celonis-job-execution-group-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Login History API API
  slug: open-celonis-login-history-api-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Members API API
  slug: open-celonis-members-api-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Notebook API
  slug: open-celonis-notebook-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Notebook Execution API
  slug: open-celonis-notebook-execution-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Notebook Resources API
  slug: open-celonis-notebook-resources-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation OpenAPI Tool Calling API
  slug: open-celonis-openapi-tool-calling-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Permissions Export API API
  slug: open-celonis-permissions-export-api-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Schedule API
  slug: open-celonis-schedule-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Schema API
  slug: open-celonis-schema-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Subscriptions API
  slug: open-celonis-subscriptions-api
- collection_type: open
  name: OpenAPI Specification Agents - Conversation Triggers API
  slug: open-celonis-triggers-api
common:
- group: other
  href: https://artifacts.apis.io/celonis/capabilities/celonis-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/celonis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/celonis/overlays/celonis-knowledge-model-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/celonis-knowledge-model-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/celonis/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.celonis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.celonis.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.celonis.com/celonis-apis/get-started-with-celonis-apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.celonis.com/celonis-apis/get-started-with-celonis-apis/
- group: operate
  title: ''
  type: Support
  url: https://community.celonis.com/
- group: company
  title: ''
  type: Blog
  url: https://www.celonis.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/celonis
- group: commercial
  title: ''
  type: Pricing
  url: https://www.celonis.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signup.celonis.com/ui/sign-up/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.celonis.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celonis.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/celonis/authentication/celonis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/celonis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/celonis/scopes/celonis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/celonis-scopes.yml
- group: agent
  href: https://artifacts.apis.io/celonis/mcp/celonis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/celonis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/celonis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/celonis/agentic-access/celonis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/celonis-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/celonis/packages/celonis-packages.yml
  title: ''
  type: Packages
  url: packages/celonis-packages.yml
- group: build
  href: https://artifacts.apis.io/celonis/packages/celonis-packages.yml
  title: ''
  type: SDKs
  url: packages/celonis-packages.yml
- group: build
  href: https://artifacts.apis.io/celonis/cli/celonis-cli.yml
  title: ''
  type: CLI
  url: cli/celonis-cli.yml
- group: start
  href: https://artifacts.apis.io/celonis/sandbox/celonis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/celonis-sandbox.yml
- group: design
  href: https://artifacts.apis.io/celonis/conventions/celonis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/celonis-conventions.yml
- group: design
  href: https://artifacts.apis.io/celonis/errors/celonis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/celonis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/celonis/data-model/celonis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/celonis-data-model.yml
- group: design
  href: https://artifacts.apis.io/celonis/asyncapi/celonis-subscription-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/celonis-subscription-webhooks.yml
- group: design
  href: https://artifacts.apis.io/celonis/lifecycle/celonis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/celonis-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.celonis.com
- group: operate
  href: https://artifacts.apis.io/celonis/lifecycle/celonis-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/celonis-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/celonis/changelog/celonis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/celonis-changelog.yml
- group: design
  href: https://artifacts.apis.io/celonis/conformance/celonis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celonis-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.celonis.com/
- group: auth
  href: https://artifacts.apis.io/celonis/security/celonis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/celonis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/celonis/security/celonis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celonis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/celonis/well-known/celonis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/celonis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/celonis/llms/celonis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celonis-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.celonis.com
- group: commercial
  href: https://artifacts.apis.io/celonis/terms/celonis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/celonis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/celonis/privacy/celonis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celonis-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/celonis/data-license/celonis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/celonis-data-license.yml
created: '2026-07-17'
description: Celonis is the process intelligence and process mining company. Its cloud platform ingests event data from enterprise systems, builds Knowledge Models of how business processes actually run, and surfaces KPIs, bottlenecks and automation opportunities. For developers Celonis publishes a Developer Center with REST APIs across Process Intelligence (Knowledge Model, AI Agent, Event Subscription), data ingestion and push, Machine Learning Workbench, Team, Permissions and SCIM, plus an official hosted Agent Tools (MCP) server, the PyCelonis Python SDK and the content-cli. Auth is via OAuth 2.0 (recommended) or API keys, with page-based pagination, x-ratelimit signaling and OData-style querying on the Knowledge Model API.
image: https://delivery-p141552-e1488202.adobeaemcloud.com/adobe/assets/urn:aaid:aem:df855fa1-2c83-4a48-8cad-536a7d5cb952/as/Meta_Image.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Celonis Agent Tools (MCP) Asset
  slug: celonis-agent-tools-mcp-asset
modified: '2026-09-16'
name: Celonis
nav: Providers
network: true
overview: 'Celonis publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents - Conversation API, Beta: OData Protocol API, Beta: Semantics for 3P AI Agents API, and 14 more. Tagged areas include Company, Automation, Process Mining, Process Intelligence, and Data.


  The Celonis catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Celonis'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Celonis API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 8
  slug: celonis-rules
scopes:
- name: Celonis Scopes
  scope_count: 2
  slug: celonis-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.86
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 61.2
    developer_ergonomics: 81.5
    discoverability: 76.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 18.8
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/celonis/celonis-2026-07-25T204910.png
security:
- kind: authentication
  name: Celonis Authentication
  slug: celonis-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Celonis Domain Security
  slug: celonis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Celonis Trust Center
  slug: celonis-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, CSA STAR
skill_count: 2
skills:
- name: Query a Celonis Knowledge Model
  slug: celonis-query-knowledge-model
- name: Subscribe to Celonis Knowledge Model events
  slug: celonis-subscribe-to-events
slug: celonis
tags:
- Company
- Automation
- Process Mining
- Process Intelligence
- Data
- Analytics
- Machine Learning
- AI Agents
- Enterprise
- Workflow Automation
website: https://www.celonis.com
---
