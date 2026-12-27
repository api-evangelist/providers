---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Microsoft Power Automate Agentic Access
  operation_count: 18
  slug: microsoft-power-automate-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.flow.microsoft.com
  baseurl_source: declared
  description: Operations for managing connections
  name: Microsoft Power Automate Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connections in an environment
    question: Which connections are available in my Power Automate environment?
  phrasing_ops: 1
  slug: microsoft-power-automate-connections-api
- baseURL: https://api.flow.microsoft.com
  baseurl_source: declared
  description: Operations for managing connectors
  name: Microsoft Power Automate Connectors API
  phrasing_intents:
  - id: listConnectors
    intent: List connectors in an environment
    question: Which connectors are available in my Power Automate environment?
  - id: getConnector
    intent: Get a connector's details
    question: What are the details of one specific connector in an environment?
  phrasing_ops: 2
  slug: microsoft-power-automate-connectors-api
- baseURL: https://api.flow.microsoft.com
  baseurl_source: declared
  description: Operations for managing Power Automate environments
  name: Microsoft Power Automate Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List Power Automate environments
    question: Which Power Automate environments can I access?
  phrasing_ops: 1
  slug: microsoft-power-automate-environments-api
- baseURL: https://api.flow.microsoft.com
  baseurl_source: declared
  description: Operations for managing flow sharing and ownership
  name: Microsoft Power Automate Flow Permissions API
  phrasing_intents:
  - id: listFlowOwners
    intent: List owners of a flow
    question: Who are the owners of a Power Automate flow?
  - id: modifyFlowOwners
    intent: Add or remove owners of a flow
    question: How do I add a new owner to a flow?
  phrasing_ops: 2
  slug: microsoft-power-automate-flow-permissions-api
- baseURL: https://api.flow.microsoft.com
  baseurl_source: declared
  description: Operations for managing flow run history
  name: Microsoft Power Automate Flow Runs API
  phrasing_intents:
  - id: listFlowRuns
    intent: List a flow's run history
    question: What has my Power Automate flow run through so far?
  - id: getFlowRun
    intent: Get a flow run's details
    question: How do I see the details of one flow run?
  - id: cancelFlowRun
    intent: Cancel a running flow run
    question: How do I stop a flow run that is still running?
  - id: resubmitFlowRun
    intent: Resubmit a completed flow run
    question: Can I rerun a flow run that already finished?
  phrasing_ops: 4
  slug: microsoft-power-automate-flow-runs-api
- baseURL: https://api.flow.microsoft.com
  baseurl_source: declared
  description: Operations for managing cloud flows
  name: Microsoft Power Automate Flows API
  phrasing_intents:
  - id: listFlows
    intent: List flows in an environment
    question: Which Power Automate flows have I created in a given environment?
  - id: createFlow
    intent: Create a flow in an environment
    question: How do I create a new Power Automate flow in an environment?
  - id: getFlow
    intent: Get a flow's details
    question: What are the details of one flow in an environment?
  - id: updateFlow
    intent: Update a flow's properties
    question: Can I change the properties of an existing flow?
  - id: deleteFlow
    intent: Delete a flow
    question: How do I delete a flow from an environment?
  - id: turnOnFlow
    intent: Start (activate) a flow
    question: How do I activate a flow so it can run?
  - id: turnOffFlow
    intent: Stop (deactivate) a flow
    question: How do I stop a flow from running?
  - id: listCallbackUrl
    intent: Get a flow's callback URL
    question: What callback URL does a flow use?
  phrasing_ops: 8
  slug: microsoft-power-automate-flows-api
- description: Microsoft Power Automate is a cloud-based workflow automation platform that lets organizations build automated workflows, robotic process automation, business process flows, and AI-assisted automation
  name: Microsoft Power Automate
  slug: power-automate
- description: The Desktop Flows public API enables developers to programmatically manage, run, and monitor desktop flow automations as part of robotic process automation scenarios.
  name: Power Automate Desktop Flows Public API
  slug: desktop-flows-api
- description: Programmatic access for managing cloud flows in Power Automate including creating, updating, and running flows using Dataverse and the Power Platform APIs.
  name: Power Automate Cloud Flows API
  slug: cloud-flows-api
- description: Build, register, and certify custom connectors that extend Power Automate to communicate with any REST or SOAP API across the Power Platform.
  name: Power Automate Custom Connectors
  slug: custom-connectors-api
arazzos:
- description: Find a run that is still executing, confirm it is live, and cancel it.
  name: Microsoft Power Automate Cancel an In-Flight Run
  slug: microsoft-power-automate-cancel-running-run-workflow
- description: Resolve the connectors and connections a single flow depends on.
  name: Microsoft Power Automate Audit a Flow's Connector Dependencies
  slug: microsoft-power-automate-connector-dependency-audit-workflow
- description: Walk every environment and inventory its flows, connections, and connectors.
  name: Microsoft Power Automate Environment Inventory
  slug: microsoft-power-automate-environment-inventory-workflow
- description: Confirm a flow is request-triggered, fetch its callback URL, and observe the resulting run.
  name: Microsoft Power Automate Retrieve a Flow Trigger Callback URL
  slug: microsoft-power-automate-flow-callback-url-workflow
- description: Read a flow's current owners, add or remove owners, and verify the new roster.
  name: Microsoft Power Automate Manage Flow Owners
  slug: microsoft-power-automate-manage-flow-owners-workflow
- description: Create a new cloud flow in an environment, turn it on, and read back its state.
  name: Microsoft Power Automate Provision and Activate a Flow
  slug: microsoft-power-automate-provision-flow-workflow
- description: Check a flow for in-flight runs, deactivate it, and then delete it.
  name: Microsoft Power Automate Retire a Flow Safely
  slug: microsoft-power-automate-retire-flow-workflow
- description: Stop a running flow, update its definition, restart it, and verify the result.
  name: Microsoft Power Automate Safely Update a Live Flow
  slug: microsoft-power-automate-safe-update-flow-workflow
- description: Find a failed run in a flow's history, inspect it, and resubmit its trigger.
  name: Microsoft Power Automate Triage and Resubmit a Failed Run
  slug: microsoft-power-automate-triage-failed-run-workflow
artifact_total: 86
collections:
- collection_type: postman
  name: Microsoft Power Automate Management Connections API
  slug: postman-microsoft-power-automate-connections-api
- collection_type: postman
  name: Microsoft Power Automate Management Connections Connectors API
  slug: postman-microsoft-power-automate-connectors-api
- collection_type: postman
  name: Microsoft Power Automate Management Connections Environments API
  slug: postman-microsoft-power-automate-environments-api
- collection_type: postman
  name: Microsoft Power Automate Management Connections Flow Permissions API
  slug: postman-microsoft-power-automate-flow-permissions-api
- collection_type: postman
  name: Microsoft Power Automate Management Connections Flow Runs API
  slug: postman-microsoft-power-automate-flow-runs-api
- collection_type: postman
  name: Microsoft Power Automate Management Connections Flows API
  slug: postman-microsoft-power-automate-flows-api
- collection_type: open
  name: Microsoft Power Automate Management Connections API
  slug: open-microsoft-power-automate-connections-api
- collection_type: open
  name: Microsoft Power Automate Management Connections Connectors API
  slug: open-microsoft-power-automate-connectors-api
- collection_type: open
  name: Microsoft Power Automate Management Connections Environments API
  slug: open-microsoft-power-automate-environments-api
- collection_type: open
  name: Microsoft Power Automate Management Connections Flow Permissions API
  slug: open-microsoft-power-automate-flow-permissions-api
- collection_type: open
  name: Microsoft Power Automate Management Connections Flow Runs API
  slug: open-microsoft-power-automate-flow-runs-api
- collection_type: open
  name: Microsoft Power Automate Management Connections Flows API
  slug: open-microsoft-power-automate-flows-api
common:
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/rules/microsoft-power-automate-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-automate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/rules/microsoft-power-automate-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-automate-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/rules/microsoft-power-automate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-automate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/json-ld/microsoft-power-automate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-power-automate-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/vocabulary/microsoft-power-automate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-power-automate-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/power-platform/admin/programmability-versioning-support
- group: other
  href: https://artifacts.apis.io/microsoft-power-automate/hosts/microsoft-power-automate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-power-automate-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-automate/integrations/microsoft-power-automate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-power-automate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-power-automate/vendors/microsoft-power-automate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-power-automate-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-automate/packages/microsoft-power-automate-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-power-automate-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-automate/plans/microsoft-power-automate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-power-automate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-power-automate/rate-limits/microsoft-power-automate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-power-automate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-automate/finops/microsoft-power-automate-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-power-automate-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-automate/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/power-automate/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-automate/developer/dev-enterprise-intro
- group: start
  title: ''
  type: Signup
  url: https://make.powerautomate.com/
- group: operate
  title: ''
  type: Community
  url: https://powerusers.microsoft.com/t5/Power-Automate-Community/ct-p/MPACommunity
- group: other
  title: ''
  type: Ideas
  url: https://ideas.powerautomate.com/
- group: other
  title: ''
  type: Templates
  url: https://make.powerautomate.com/templates/
- group: auth
  title: ''
  type: Trust
  url: https://www.microsoft.com/en-us/trust-center
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft-power-automate/overlays/microsoft-power-automate-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-power-automate-management-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-power-automate/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-power-automate/agentic-access/microsoft-power-automate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-power-automate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-automate/security/microsoft-power-automate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-power-automate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-automate/authentication/microsoft-power-automate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-power-automate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-automate/scopes/microsoft-power-automate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-power-automate-scopes.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-automate/packages/microsoft-power-automate-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-power-automate-packages.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-power-automate/well-known/microsoft-power-automate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-power-automate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-automate/well-known/microsoft-power-automate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-power-automate-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-power-automate/mcp/microsoft-power-automate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/microsoft-power-automate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-power-automate/llms/microsoft-power-automate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-power-automate-llms.txt
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/conformance/microsoft-power-automate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-power-automate-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/errors/microsoft-power-automate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-power-automate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/lifecycle/microsoft-power-automate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-power-automate-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-automate/security/microsoft-power-automate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-power-automate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-automate/security/microsoft-power-automate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-power-automate-trust-center.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/conventions/microsoft-power-automate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-power-automate-conventions.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-power-automate/changelog/microsoft-power-automate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-power-automate-changelog.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-automate/cli/microsoft-power-automate-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-power-automate-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/components/microsoft-power-automate-components.yml
  title: ''
  type: Components
  url: components/microsoft-power-automate-components.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/data-model/microsoft-power-automate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-power-automate-data-model.yml
- group: start
  title: ''
  type: Portal
  url: https://make.powerautomate.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.microsoft.com/en-us/power-automate/
- group: company
  title: ''
  type: Blog
  url: https://powerautomate.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: Support
  url: https://powerautomate.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.powerplatform.microsoft.com/
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/powerplatform/power-automate
- group: commercial
  title: ''
  type: Pricing
  url: https://powerautomate.microsoft.com/en-us/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/servicesagreement
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/microsoft/PowerApps-Samples
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/json-ld/microsoft-power-automate-management-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-power-automate-management-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/rules/microsoft-power-automate-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/microsoft-power-automate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/vocabulary/microsoft-power-automate-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-power-automate-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-environment-inventory-workflow.yml
  title: Microsoft Power Automate Inventory an Environment's Flows, Connections, and Connectors
  type: Arazzo
  url: arazzo/microsoft-power-automate-environment-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-provision-flow-workflow.yml
  title: Microsoft Power Automate Provision and Activate a Flow
  type: Arazzo
  url: arazzo/microsoft-power-automate-provision-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-safe-update-flow-workflow.yml
  title: Microsoft Power Automate Safely Update a Live Flow
  type: Arazzo
  url: arazzo/microsoft-power-automate-safe-update-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-retire-flow-workflow.yml
  title: Microsoft Power Automate Retire a Flow Safely
  type: Arazzo
  url: arazzo/microsoft-power-automate-retire-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-triage-failed-run-workflow.yml
  title: Microsoft Power Automate Triage and Resubmit a Failed Run
  type: Arazzo
  url: arazzo/microsoft-power-automate-triage-failed-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-cancel-running-run-workflow.yml
  title: Microsoft Power Automate Cancel an In-Flight Run
  type: Arazzo
  url: arazzo/microsoft-power-automate-cancel-running-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-manage-flow-owners-workflow.yml
  title: Microsoft Power Automate Manage Flow Owners
  type: Arazzo
  url: arazzo/microsoft-power-automate-manage-flow-owners-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-connector-dependency-audit-workflow.yml
  title: Microsoft Power Automate Audit a Flow's Connector Dependencies
  type: Arazzo
  url: arazzo/microsoft-power-automate-connector-dependency-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-automate/arazzo/microsoft-power-automate-flow-callback-url-workflow.yml
  title: Microsoft Power Automate Retrieve a Flow Trigger Callback URL
  type: Arazzo
  url: arazzo/microsoft-power-automate-flow-callback-url-workflow.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-automate/terms/microsoft-power-automate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-power-automate-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-power-automate/deprecation/microsoft-power-automate-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-power-automate-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-power-automate/eligibility/microsoft-power-automate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-power-automate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-power-automate/ai-preferences/microsoft-power-automate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-power-automate-ai-preferences.yml
coverage:
  checked: '2026-11-12'
  detail: No new surface this pass; the Power Automate management host api.flow.microsoft.com publishes no anonymous contract and its /mcp endpoint answers 401 to unauthenticated calls, so artifacts remain those from the 2026-11-05 pass.
  evidence:
  - status: 401
    url: https://api.flow.microsoft.com/mcp
  reason: auth-required
  state: gated
created: '2024'
description: Microsoft Power Automate is a cloud-based service that helps you create automated workflows between your favorite apps and services to synchronize files, get notifications, collect data, and automate business processes. It supports automated, instant, and scheduled cloud flows, as well as desktop flows for robotic process automation.
examples:
- key_count: 2
  name: Power Automate Management Api Connector Example
  slug: power-automate-management-api-connector-example
- key_count: 3
  name: Power Automate Management Api Environment Example
  slug: power-automate-management-api-environment-example
- key_count: 4
  name: Power Automate Management Api Flow Example
  slug: power-automate-management-api-flow-example
- key_count: 4
  name: Power Automate Management Api Flow Run Example
  slug: power-automate-management-api-flow-run-example
features:
- description: Create event-triggered automations that run when specific events occur.
  name: Automated Cloud Flows
- description: Start automations on demand with the push of a button.
  name: Instant Cloud Flows
- description: Run automations on a recurring schedule.
  name: Scheduled Cloud Flows
- description: Automate desktop and legacy application tasks using robotic process automation.
  name: Desktop Flows (RPA)
- description: Create flows using natural language descriptions powered by AI.
  name: Copilot Integration
- description: Connect to over 1000 pre-built connectors for Microsoft and third-party services.
  name: 1000+ Connectors
- description: Build custom connectors using OpenAPI definitions.
  name: Custom Connectors
- description: Start from pre-built templates for common automation scenarios.
  name: Flow Templates
- description: Build approval workflows with built-in support for multi-stage approvals.
  name: Approval Workflows
- description: Configure error handling, retry policies, and notifications for flow failures.
  name: Error Handling
finops:
- has_sources: true
  method: derived
  name: Microsoft Power Automate Finops
  primary_unit: bot
  service_category: ''
  slug: microsoft-power-automate-finops
  template: false
image: https://powerautomate.microsoft.com/images/application-logos/svg/powerautomate.svg
integrations:
- description: Deep integration with SharePoint, Outlook, Teams, and other Microsoft 365 apps.
  name: Microsoft 365
- description: Native integration with Dataverse for data storage and management.
  name: Microsoft Dataverse
- description: Connect to Azure Logic Apps, Functions, and other Azure services.
  name: Azure Services
- description: Automate business processes within Dynamics 365 CRM and ERP.
  name: Dynamics 365
- description: Connect to SAP systems for enterprise process automation.
  name: SAP
- description: Integrate with Salesforce for CRM automation workflows.
  name: Salesforce
json_schemas:
- name: ConnectionList
  property_count: 1
  slug: microsoft-power-automate-connection-list
- name: FlowOwnerModifyRequest
  property_count: 2
  slug: microsoft-power-automate-flow-owner-modify-request
- name: FlowPermissionList
  property_count: 1
  slug: microsoft-power-automate-flow-permission-list
- name: Connector
  property_count: 2
  slug: power-automate-management-api-connector
- name: Environment
  property_count: 3
  slug: power-automate-management-api-environment
- name: FlowRun
  property_count: 4
  slug: power-automate-management-api-flow-run
- name: Flow
  property_count: 4
  slug: power-automate-management-api-flow
json_structures:
- name: Power Automate Management Api Connector Structure
  property_count: 2
  slug: power-automate-management-api-connector-structure
- name: Power Automate Management Api Environment Structure
  property_count: 3
  slug: power-automate-management-api-environment-structure
- name: Power Automate Management Api Flow Run Structure
  property_count: 4
  slug: power-automate-management-api-flow-run-structure
- name: Power Automate Management Api Flow Structure
  property_count: 4
  slug: power-automate-management-api-flow-structure
jsonld:
- class_count: 25
  name: Microsoft Power Automate Context
  property_count: 42
  slug: microsoft-power-automate-context
- class_count: 6
  name: Microsoft Power Automate Management Api Context
  property_count: 17
  slug: microsoft-power-automate-management-api-context
layout: provider
modified: '2026-06-20'
name: Microsoft Power Automate
nav: Providers
network: true
overview: 'Microsoft Power Automate is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Connections API, Connectors API, Environments API, and 7 more. Tagged areas include Automation, Business Process, Integration, Low-Code, and Microsoft.


  The Microsoft Power Automate catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Power Automate''s developer surface includes documentation, getting-started guide, signup flow, authentication, changelog, CLI, developer portal, and 66 more developer resources.'
plans:
- name: Microsoft Power Automate Plans Pricing
  plan_count: 6
  slug: microsoft-power-automate-plans-pricing
- name: Microsoft Power Automate Price Estimates
  plan_count: 0
  slug: microsoft-power-automate-price-estimates
random_paper: 13
rate_limits:
- limit_count: 5
  name: Microsoft Power Automate Rate Limits
  slug: microsoft-power-automate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Power Automate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-power-automate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Microsoft Power Automate API Rules
  rule_count: 75
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 5
  slug: microsoft-power-automate-rules
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Microsoft Power Automate API Rules
  rule_count: 28
  severity_counts:
    error: 15
    hint: 0
    info: 2
    warn: 11
  slug: microsoft-power-automate-spectral-rules
scopes:
- name: Microsoft Power Automate Scopes
  scope_count: 1
  slug: microsoft-power-automate-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 13.2
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.7
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 35.8
    developer_ergonomics: 73.3
    discoverability: 71.4
    operational_transparency: 54.8
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-power-automate/microsoft-power-automate-2026-08-17T083607.png
security:
- kind: authentication
  name: Microsoft Power Automate Authentication
  slug: microsoft-power-automate-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Power Automate Domain Security
  slug: microsoft-power-automate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Power Automate Vulnerability Disclosure
  slug: microsoft-power-automate-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Power Automate Trust Center
  slug: microsoft-power-automate-trust-center
  summary_line: GDPR
slug: microsoft-power-automate
solutions:
- description: Premium plan with advanced connectors, AI Builder, and process mining.
  name: Power Automate Premium
- description: Per-process licensing for unattended RPA and hosted machines.
  name: Power Automate Process
- description: Hosted machine groups for scaling desktop automation.
  name: Power Automate Hosted
tags:
- Automation
- Business Process
- Integration
- Low-Code
- Microsoft
- Power Platform
- RPA
- Workflows
- Workflow Automation
use_cases:
- description: Automatically process, route, and respond to emails based on content or sender.
  name: Email Automation
- description: Keep data synchronized across multiple systems and applications.
  name: Data Synchronization
- description: Automate business approval workflows across teams and departments.
  name: Approval Processes
- description: Automate document creation, routing, and archival workflows.
  name: Document Processing
- description: Automate IT helpdesk tickets, provisioning, and monitoring workflows.
  name: IT Process Automation
- description: Track brand mentions and automatically respond or alert teams.
  name: Social Media Monitoring
website: https://www.microsoft.com/
---
