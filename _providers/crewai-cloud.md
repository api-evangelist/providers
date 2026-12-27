---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CrewAI Cloud Agentic Access
  operation_count: 5
  slug: crewai-cloud-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Outbound event streaming for AMP crew executions. When you kick off a crew you can supply three callback URLs — taskWebhookUrl (fired after each task completes), stepWebhookUrl (fired after each agent
  name: CrewAI AMP Webhook Streaming
  slug: crewai-amp-webhook-streaming
- description: Model Context Protocol server published by CrewAI Inc. that exposes AMP crew deployment operations and status tracking to MCP-compatible agents and IDEs. Lets Claude, Cursor, and other MCP clients lis
  name: CrewAI Enterprise MCP Server
  slug: crewai-enterprise-mcp-server
- baseURL: https://{crew-name}.crewai.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Blog Posts API from CrewAI Cloud — 1 operation(s) for blog posts.
  name: CrewAI Cloud Blog Posts API
  phrasing_intents:
  - id: listBlogPosts
    intent: List blog posts
    question: What blog posts are published on the CrewAI marketing site?
  phrasing_ops: 1
  slug: crewai-cloud-blog-posts-api
- baseURL: https://{crew-name}.crewai.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Case Studies API from CrewAI Cloud — 1 operation(s) for case studies.
  name: CrewAI Cloud Case Studies API
  phrasing_intents:
  - id: listCaseStudies
    intent: List customer case studies
    question: Which companies have used CrewAI in production?
  phrasing_ops: 1
  slug: crewai-cloud-case-studies-api
- baseURL: https://{crew-name}.crewai.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Events API from CrewAI Cloud — 1 operation(s) for events.
  name: CrewAI Cloud Events API
  phrasing_intents:
  - id: listEvents
    intent: List public events
    question: What events are on the marketing site?
  phrasing_ops: 1
  slug: crewai-cloud-events-api
- baseURL: https://{crew-name}.crewai.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from CrewAI Cloud — 1 operation(s) for health.
  name: CrewAI Cloud Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health
    question: Is the CrewAI service up and responding?
  phrasing_ops: 1
  slug: crewai-cloud-health-api
- baseURL: https://{crew-name}.crewai.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Webinars API from CrewAI Cloud — 1 operation(s) for webinars.
  name: CrewAI Cloud Webinars API
  phrasing_intents:
  - id: listWebinars
    intent: List webinars
    question: What webinars are scheduled on the CrewAI site?
  phrasing_ops: 1
  slug: crewai-cloud-webinars-api
arazzos:
- description: Discover the inputs a crew expects, then launch an execution with them.
  name: CrewAI AMP Discover Inputs and Kick Off
  slug: crewai-cloud-discover-inputs-and-kickoff-workflow
- description: Discover inputs, kick off a crew, poll to completion, and return the result.
  name: CrewAI AMP Full Run With Result
  slug: crewai-cloud-full-run-with-result-workflow
- description: Launch a crew execution and poll its status until it completes or errors.
  name: CrewAI AMP Kick Off and Poll Until Complete
  slug: crewai-cloud-kickoff-and-poll-until-complete-workflow
- description: Kick off a crew, poll until it pauses for review, deliver feedback, and poll again.
  name: CrewAI AMP Kick Off With Human-in-the-Loop Review
  slug: crewai-cloud-kickoff-with-hitl-review-workflow
- description: Inspect an existing execution, deliver human feedback, then poll until it settles.
  name: CrewAI AMP Resume a Paused Execution
  slug: crewai-cloud-resume-paused-execution-workflow
artifact_total: 66
asyncapis:
- description: 'Outbound webhook events published by CrewAI AMP during crew execution. Three callback URLs can be supplied per kickoff — `taskWebhookUrl`, `stepWebhookUrl`, and `crewWebhookUrl`. AMP POSTs JSON event '
  name: CrewAI AMP Webhook Streaming
  slug: crewai-amp-webhooks-asyncapi
collections:
- collection_type: postman
  name: CrewAI AMP REST API
  slug: postman-crewai-amp-rest-api
- collection_type: open
  name: CrewAI AMP REST API
  slug: open-crewai-amp-rest-api
- collection_type: open
  name: CrewAI AMP REST Inputs API
  slug: open-crewai-cloud-inputs-api
- collection_type: open
  name: CrewAI AMP REST Inputs Kickoff API
  slug: open-crewai-cloud-kickoff-api
- collection_type: open
  name: CrewAI AMP REST Inputs Resume API
  slug: open-crewai-cloud-resume-api
- collection_type: open
  name: CrewAI AMP REST Inputs Status API
  slug: open-crewai-cloud-status-api
common:
- group: agent
  href: https://artifacts.apis.io/crewai-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/crewai-cloud/packages/crewai-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/crewai-cloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crewai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crewai.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crewai.com/developers
- group: design
  href: https://artifacts.apis.io/crewai-cloud/rules/crewai-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/crewai-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/crewai-cloud/rules/crewai-cloud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/crewai-cloud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/crewai-cloud/rules/crewai-cloud-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/crewai-cloud-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/crewai-cloud/rules/crewai-amp-rest-api-rules.yml
  title: ''
  type: Spectral
  url: rules/crewai-amp-rest-api-rules.yml
- group: design
  href: https://artifacts.apis.io/crewai-cloud/json-ld/crewai-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crewai-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/crewai-cloud/vocabulary/crewai-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crewai-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crewai-cloud/asyncapi/crewai-amp-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/crewai-amp-webhooks-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/crewai-cloud/changelog/crewai-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crewai-cloud-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/crewAIInc/crewAI/blob/main/.github/security.md
- group: design
  href: https://artifacts.apis.io/crewai-cloud/conformance/crewai-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crewai-cloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/crewai-cloud/overlays/crewai-cloud-blog-posts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crewai-cloud-blog-posts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crewai-cloud/llms/crewai-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crewai-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/crewai-cloud/a2a/crewai-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/crewai-cloud-a2a.yml
- group: build
  href: https://artifacts.apis.io/crewai-cloud/mcp/crewai-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crewai-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crewai-cloud/mcp/crewai-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crewai-cloud-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crewai-cloud/well-known/crewai-cloud-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crewai-cloud-www-security.txt
- group: auth
  href: https://artifacts.apis.io/crewai-cloud/well-known/crewai-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crewai-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/crewai-cloud/well-known/crewai-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crewai-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/crewai-cloud/hosts/crewai-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crewai-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/crewai-cloud/integrations/crewai-cloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crewai-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crewai-cloud/vendors/crewai-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crewai-cloud-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://login.crewai.com/sign-up?redirect_uri=https%3A%2F%2Fapp.crewai.com%2Fauth%2Fworkos%2Fcallback&authorization_session_id=01M99Z6MFVD83CSA235FWSC575
- group: auth
  href: https://artifacts.apis.io/crewai-cloud/scopes/crewai-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crewai-cloud-scopes.yml
- group: agent
  href: https://artifacts.apis.io/crewai-cloud/agentic-access/crewai-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crewai-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crewai-cloud/security/crewai-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crewai-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crewai-cloud/security/crewai-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crewai-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crewai-cloud/authentication/crewai-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crewai-cloud-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/crewai-cloud/overview
- group: company
  title: ''
  type: Website
  url: https://www.crewai.com
- group: start
  title: ''
  type: Signup
  url: https://app.crewai.com
- group: start
  title: ''
  type: Console
  url: https://app.crewai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crewai.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.crewai.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crewai.com/en/enterprise/guides/deploy-to-amp
- group: docs
  title: ''
  type: APIReference
  url: https://docs.crewai.com/en/api-reference/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://docs.crewai.com/en/api-reference/introduction
- group: design
  title: ''
  type: Webhooks
  url: https://docs.crewai.com/en/enterprise/features/webhook-streaming
- group: build
  title: CrewAI Python Framework
  type: SDKs
  url: https://github.com/crewAIInc/crewai
- group: build
  title: CrewAI Tools
  type: SDKs
  url: https://github.com/crewAIInc/crewai-tools
- group: build
  title: CrewAI CLI
  type: CLI
  url: https://docs.crewai.com/en/concepts/cli
- group: build
  title: Crew Studio (Visual Editor)
  type: Tools
  url: https://docs.crewai.com/en/enterprise/features/crew-studio
- group: build
  title: CrewAI Enterprise MCP Server
  type: Tools
  url: https://github.com/crewAIInc/enterprise-mcp-server
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crewAIInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crewai-inc
- group: company
  title: ''
  type: Blog
  url: https://blog.crewai.com
- group: operate
  title: ''
  type: Forums
  url: https://community.crewai.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crewai.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.crewai.com/en/release-notes
- group: commercial
  title: ''
  type: Plans
  url: https://www.crewai.com/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crewai.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://docs.crewai.com/en/enterprise/integrations
- group: docs
  title: Single Sign-On (SSO)
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/sso
- group: docs
  title: Role-Based Access Control
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/rbac
- group: docs
  title: Secrets Manager Overview
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/overview
- group: docs
  title: AWS Secrets Manager
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/aws
- group: docs
  title: AWS Workload Identity Federation
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/aws-workload-identity
- group: docs
  title: Azure Key Vault
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/azure
- group: docs
  title: Azure Workload Identity Federation
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/azure-workload-identity
- group: docs
  title: Google Cloud Secret Manager
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/gcp
- group: docs
  title: GCP Workload Identity Federation
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/secrets-manager/gcp-workload-identity
- group: docs
  title: Traces
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/traces
- group: docs
  title: PII Redaction for Traces
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/pii-trace-redactions
- group: docs
  title: Hallucination Guardrail
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/hallucination-guardrail
- group: docs
  title: OpenTelemetry Export
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/guides/capture_telemetry_logs
- group: docs
  title: Automations
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/automations
- group: docs
  title: Triggers
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/guides/automation-triggers
- group: docs
  title: Flow HITL Management
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/flow-hitl-management
- group: docs
  title: Agent Repositories
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/agent-repositories
- group: docs
  title: Marketplace
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/marketplace
- group: docs
  title: A2A on AMP
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/features/a2a
- group: docs
  title: Tool Repository
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/guides/tool-repository
- group: docs
  title: Custom MCP Servers
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/guides/custom-mcp-server
- group: docs
  title: Production Architecture
  type: Documentation
  url: https://docs.crewai.com/en/concepts/production-architecture
- group: docs
  title: FAQs
  type: Documentation
  url: https://docs.crewai.com/en/enterprise/resources/frequently-asked-questions
- group: commercial
  href: https://artifacts.apis.io/crewai-cloud/plans/crewai-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crewai-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crewai-cloud/rate-limits/crewai-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crewai-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crewai-cloud/finops/crewai-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/crewai-cloud-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crewaiinc/crewAI
coverage:
  checked: '2026-12-08'
  detail: The provider's documentation is a JavaScript‑rendered marketing site with only a public JSON spec for the marketing API.
  evidence:
  - status: 200
    url: https://crewai.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-24'
description: CrewAI Cloud (CrewAI AMP) is the managed Agent Management Platform for deploying, monitoring, scaling, and governing CrewAI multi-agent workflows in production. AMP exposes a per-crew REST API for kickoff, status, inputs, and human-in-the-loop resume operations, plus webhook streaming for task, step, and crew events. The platform ships in two deployment modes — AMP Cloud (managed, multi-tenant at app.crewai.com) and AMP Factory (self-hosted on AWS, Azure, or GCP) — and layers RBAC, SSO, secrets manager federation (AWS/Azure/GCP), agent and tool repositories, a marketplace, A2A communication, automations and triggers, traces with PII redaction, and observability exports on top of the open-source CrewAI framework.
examples:
- key_count: 2
  name: CrewAI Cloud Kickoff Example
  slug: crewai-cloud-kickoff-example
- key_count: 2
  name: CrewAI Cloud Resume Example
  slug: crewai-cloud-resume-example
- key_count: 2
  name: CrewAI Cloud Status Example
  slug: crewai-cloud-status-example
features:
- Two deployment modes — AMP Cloud (managed at app.crewai.com) and AMP Factory (self-hosted on AWS, Azure, or GCP)
- Per-crew REST API at https://{crew-name}.crewai.com with /inputs, /kickoff, /status/{id}, and /resume endpoints
- Bearer token authentication with organization-level and user-scoped tokens issued from the dashboard Status tab
- Webhook streaming with task, step, and crew event callback URLs supplied per kickoff
- Crew Studio visual editor with AI copilot for building crews and flows without code
- GitHub integration and CrewAI CLI deployment paths to AMP
- Automations with triggers from Gmail, Google Calendar, Google Drive, OneDrive, Outlook, HubSpot, Salesforce, Slack, Microsoft Teams, and Zapier
- 40+ enterprise integrations including Salesforce, HubSpot, Stripe, Shopify, Zendesk, Jira, Linear, Asana, ClickUp, Notion, Slack, Microsoft Teams, Outlook, Gmail, Google Workspace, Microsoft 365, Box, SharePoint, and GitHub
- Flow human-in-the-loop management with /resume endpoint for approve/retry decisions
- Hallucination guardrail and PII redaction for traces
- Role-based access control (RBAC) and team management
- Single Sign-On with Microsoft Entra and Okta (OAuth2 strategy published as crewai-omniauth-okta)
- Secrets manager federation with AWS Secrets Manager, Azure Key Vault, GCP Secret Manager, plus AWS, Azure, and GCP Workload Identity (OIDC) federation
- Traces dashboard for monitoring crew runs and OpenTelemetry export for external pipelines
- Observability integrations with Arize Phoenix, Braintrust, Datadog, Galileo, Langfuse, Langtrace, MLflow, Opik, Portkey, and Weave
- Agent Repositories for sharing and reusing agents across teams
- Marketplace for discovering, installing, and governing reusable agents, tools, and crews
- A2A on AMP — agent-to-agent communication with distributed state
- Tool Repository, Custom MCP Servers, and private package registry support
- Azure OpenAI and Vertex AI with Workload Identity LLM provider setup
- React component export for embedding crews into web apps
- MCP server (crewAIInc/enterprise-mcp-server) for managing deployments from MCP-compatible IDEs and agents
- 50 free workflow executions per month on the Basic tier; $0.50 per additional execution
- Enterprise tier includes up to 30,000 free executions per month, dedicated support, 50 hours of development per month, on-site support and training
- Used by 60% of Fortune 500 companies; runs 450M+ agentic workflows per month
finops:
- has_sources: true
  method: derived
  name: CrewAI Cloud Finops
  primary_unit: ''
  service_category: ''
  slug: crewai-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crewai-cloud.png
json_schemas:
- name: CrewAI AMP Kickoff
  property_count: 5
  slug: crewai-cloud-kickoff
- name: CrewAI AMP Resume Request
  property_count: 7
  slug: crewai-cloud-resume
- name: CrewAI AMP Kickoff Status
  property_count: 0
  slug: crewai-cloud-status
json_structures:
- name: CrewAI Cloud Kickoff Structure
  property_count: 0
  slug: crewai-cloud-kickoff-structure
jsonld:
- class_count: 27
  name: Crewai Cloud Context
  property_count: 10
  slug: crewai-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at crewai.com over HTTP; 5 tools listed.
  name: CrewAI Cloud MCP Server
  slug: crewai-cloud
modified: '2026-05-24'
name: CrewAI Cloud
nav: Providers
network: true
overview: 'CrewAI Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CrewAI AMP Webhook Streaming, Blog Posts API, Case Studies API, and 4 more. Tagged areas include AI Agents, AI Agent Platform, Agent Orchestration, Multi-Agent Systems, and Agent Management Platform.


  The CrewAI Cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  CrewAI Cloud''s developer surface includes changelog, signup flow, authentication, developer console, documentation, getting-started guide, API reference, and 77 more developer resources.'
plans:
- name: CrewAI Cloud Plans Pricing
  plan_count: 2
  slug: crewai-cloud-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: CrewAI Cloud Rate Limits
  slug: crewai-cloud-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: CrewAI Cloud — crewai amp rest api rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: crewai-amp-rest-api-rules
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: CrewAI Cloud — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: crewai-cloud-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CrewAI Cloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: crewai-cloud-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CrewAI Cloud API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: crewai-cloud-rules
scopes:
- name: CrewAI Cloud Scopes
  scope_count: 9
  slug: crewai-cloud-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 50.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.04
  coverage:
    artifact_dirs: 42
    catalog_earned: 63.0
    catalog_earned_first_party: 8.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 64.9
    developer_ergonomics: 50.0
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/crewai-cloud/crewai-cloud-2026-06-20T175231.png
security:
- kind: authentication
  name: CrewAI Cloud Authentication
  slug: crewai-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CrewAI Cloud Domain Security
  slug: crewai-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CrewAI Cloud Vulnerability Disclosure
  slug: crewai-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: list-blog-posts
  slug: crewai-cloud-list-blog-posts
  url: https://artifacts.apis.io/crewai-cloud/skills/crewai-cloud-list-blog-posts.md
slug: crewai-cloud
tags:
- AI Agents
- AI Agent Platform
- Agent Orchestration
- Multi-Agent Systems
- Agent Management Platform
- Managed Agents
- Automation
- Observability
- Human-in-the-loop
- A2A
website: https://www.crewai.com
---
