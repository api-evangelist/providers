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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 1
  name: Concord Agentic Access
  operation_count: 117
  slug: concord-com-agentic-access
  summary_line: 117 operations · 71 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Primary REST API for Concord platform providing access to contracts, templates, and other resources.
  name: Concord Main API
  slug: concord-com-main-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: An Agreement is a contract, disregarding its status. A draft, a contract in progress, a negotiation, an executed document, a template are Agreements. You can create, edit and share Agreements.
  name: Concord Agreement API
  slug: concord-com-agreement-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The Agreement Versions API from Concord — 1 operation(s) for agreement versions.
  name: Concord Agreement Versions API
  slug: concord-com-agreement-versions-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Once you have created an automated template in Concord, you can then create and customize contracts to send out for collaboration and signature. You can designate which content will be variable. Varia
  name: Concord Automated Template API
  slug: concord-com-automated-template-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Clause library related API
  name: Concord Clause Library API
  slug: concord-com-clause-library-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Custom branding related API
  name: Concord Custom Branding API
  slug: concord-com-custom-branding-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Organization groups related API
  name: Concord Organization Groups API
  slug: concord-com-organization-groups-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Organization invitation related API
  name: Concord Organization invitation API
  slug: concord-com-organization-invitation-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Organization members related API
  name: Concord Organization Members API
  slug: concord-com-organization-members-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Report related API
  name: Concord Report API
  slug: concord-com-report-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: User related API
  name: Concord User API
  slug: concord-com-user-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The User integrations API from Concord — 1 operation(s) for user integrations.
  name: Concord User integrations API
  slug: concord-com-user-integrations-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The agents API from Concord, for agents.
  name: Concord Agents API
  slug: concord-com-agents-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: AI runs and the assistant — ask the assistant a question, start a run of AI work, attach to its event stream, read its events and stop it. A program reaches only the runs it made; a run's approvals ar
  name: Concord AI API
  slug: concord-com-ai-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The analytics API from Concord, for analytics.
  name: Concord Analytics API
  slug: concord-com-analytics-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: API keys — mint, list, rotate and revoke the `crd_*` keys that authenticate this API.
  name: Concord API Keys API
  slug: concord-com-api-keys-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Approval workflows — templates, stages and event catalog for multi-step approval chains.
  name: Concord Approval Workflows API
  slug: concord-com-approval-workflows-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Approval requests — runtime approval instances raised from workflows, with decisions and delegations.
  name: Concord Approvals API
  slug: concord-com-approvals-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Audit log — the immutable business-event trail for the organization.
  name: Concord Audits API
  slug: concord-com-audits-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Batch — dispatch up to 100 sub-requests through the full v1 middleware chain in one call.
  name: Concord Batch API
  slug: concord-com-batch-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The bulk-sends API from Concord, for bulk-sends.
  name: Concord Bulk Sends API
  slug: concord-com-bulk-sends-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The catalog API from Concord, for catalog.
  name: Concord Catalog API
  slug: concord-com-catalog-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Collaboration — realtime presence and shared-editing sessions.
  name: Concord Collaboration API
  slug: concord-com-collaboration-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The companies API from Concord, for companies.
  name: Concord Companies API
  slug: concord-com-companies-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Contract types (agreement types) — the taxonomy agreements are classified under, with tree, merge and versioning.
  name: Concord Contract Types API
  slug: concord-com-contract-types-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Counterparties — the external organizations and contacts you contract with.
  name: Concord Counterparties API
  slug: concord-com-counterparties-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: CRM — HubSpot/Salesforce deal context, schema discovery and lifecycle mappings.
  name: Concord CRM API
  slug: concord-com-crm-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Deadlines — contractual dates and renewal milestones.
  name: Concord Deadlines API
  slug: concord-com-deadlines-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The desk API from Concord, for desk.
  name: Concord Desk API
  slug: concord-com-desk-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Document capabilities — classification, tracking, parsing and diffing over stored documents.
  name: Concord Document Capabilities API
  slug: concord-com-document-capabilities-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Document comments — anchored discussion threads on documents.
  name: Concord Document Comments API
  slug: concord-com-document-comments-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Document forensics — access history and watermark verification.
  name: Concord Document Forensics API
  slug: concord-com-document-forensics-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Document management — OCR, comparison, merge fields, hashing and versioning operations.
  name: Concord Document Management API
  slug: concord-com-document-management-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Document requests — requests filled from an intake form.
  name: Concord Document Requests API
  slug: concord-com-document-requests-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: 'Documents — the contracts at the core of the platform: create, read, update, delete, content, versions and extracted fields.'
  name: Concord Documents API
  slug: concord-com-documents-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Signature envelopes — create, void and download executed envelopes and their evidence.
  name: Concord Envelopes API
  slug: concord-com-envelopes-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: E-signatures — envelope dispatch, status and bulk signing operations.
  name: Concord Esignatures API
  slug: concord-com-esignatures-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Export — single-resource data export jobs.
  name: Concord Export API
  slug: concord-com-export-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Extractions — AI field-extraction jobs over documents.
  name: Concord Extractions API
  slug: concord-com-extractions-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Field transition requirements — required-field rules gating stage transitions.
  name: Concord Field Transition Requirements API
  slug: concord-com-field-transition-requirements-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Fields — custom field definitions and values.
  name: Concord Fields API
  slug: concord-com-fields-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Import — bulk import jobs with per-item status and error reports.
  name: Concord Import API
  slug: concord-com-import-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Imports — bulk import jobs with per-item status and error reports.
  name: Concord Imports API
  slug: concord-com-imports-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Intake — the intake forms that take requests and the routing rules that pick each request's owner.
  name: Concord Intake API
  slug: concord-com-intake-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Integrations — third-party connectors and sync state.
  name: Concord Integrations API
  slug: concord-com-integrations-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Intelligence — AI negotiation, diff, playbook and relationship analysis.
  name: Concord Intelligence API
  slug: concord-com-intelligence-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Lifecycle statuses — the custom stage pipeline for agreements.
  name: Concord Lifecycle Statuses API
  slug: concord-com-lifecycle-statuses-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Metadata templates — typed metadata schemas per resource type.
  name: Concord Metadata Templates API
  slug: concord-com-metadata-templates-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: OAuth — OAuth 2.1 app registration and grant management.
  name: Concord OAuth API
  slug: concord-com-oauth-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Obligations — extracted contractual duties with evidence links.
  name: Concord Obligations API
  slug: concord-com-obligations-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The org-webhooks API from Concord, for org-webhooks.
  name: Concord Org Webhooks API
  slug: concord-com-org-webhooks-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Permissions — FGA authorization checks and role introspection.
  name: Concord Permissions API
  slug: concord-com-permissions-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Playbooks — negotiation and review playbooks.
  name: Concord Playbooks API
  slug: concord-com-playbooks-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The records API from Concord, for records.
  name: Concord Records API
  slug: concord-com-records-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: API request logs — recent inbound API calls for the organization, with status code, latency and request/response bodies for debugging.
  name: Concord Requests API
  slug: concord-com-requests-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The review-tables API from Concord, for review-tables.
  name: Concord Review Tables API
  slug: concord-com-review-tables-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The reviews API from Concord, for reviews.
  name: Concord Reviews API
  slug: concord-com-reviews-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Sandbox — synthetic test data and sandbox-mode utilities.
  name: Concord Sandbox API
  slug: concord-com-sandbox-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Saved metrics — named, org-scoped analytics pins (source + dimensions + config).
  name: Concord Saved Metrics API
  slug: concord-com-saved-metrics-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Saved views — named list-view configurations.
  name: Concord Saved Views API
  slug: concord-com-saved-views-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Scheduled reports — recurring report generation and delivery.
  name: Concord Scheduled Reports API
  slug: concord-com-scheduled-reports-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Search — full-text, semantic and structured search across the workspace.
  name: Concord Search API
  slug: concord-com-search-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Signature fields — placed signing fields on documents.
  name: Concord Signature Fields API
  slug: concord-com-signature-fields-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Tasks — work items with subtasks, dependencies and comments.
  name: Concord Tasks API
  slug: concord-com-tasks-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Templates — agreement templates for drafting.
  name: Concord Templates API
  slug: concord-com-templates-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Uploads — presigned direct-to-storage upload sessions.
  name: Concord Uploads API
  slug: concord-com-uploads-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: The user-preferences API from Concord, for user-preferences.
  name: Concord User Preferences API
  slug: concord-com-user-preferences-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Users — organization members and self-service profile.
  name: Concord Users API
  slug: concord-com-users-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Workflows — automation rules, custom events and escalation chains.
  name: Concord Workflows API
  slug: concord-com-workflows-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Workspaces — the workspace containers within an organization.
  name: Concord Workspaces API
  slug: concord-com-workspaces-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Events — business-event queries over the organization's activity stream.
  name: Concord Events API
  slug: concord-com-events-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Folders — the agreement organization hierarchy.
  name: Concord Folders API
  slug: concord-com-folders-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Organization — profile, branding, roles and signatories.
  name: Concord Organization API
  slug: concord-com-organization-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Signature requests — signing ceremonies, providers and assigned signers.
  name: Concord Signature API
  slug: concord-com-signature-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Tags — organizational labels for agreements and resources.
  name: Concord Tags API
  slug: concord-com-tags-api
- baseURL: https://api.concordnow.com/api/rest/1
  baseurl_source: declared
  description: Events sent by Concord to your custom URL.
  name: Concord Webhooks (Outbound Events)
  slug: concord-com-webhooks-api
artifact_total: 239
asyncapis:
- description: ''
  name: Concord Com Webhooks
  slug: concord-com-webhooks
collections:
- collection_type: open
  name: Concord Agreements API
  slug: open-concord-com-agreements-api
- collection_type: open
  name: Concord Agreements Organizations API
  slug: open-concord-com-organizations-api
- collection_type: open
  name: Concord Agreements Templates API
  slug: open-concord-com-templates-api
- collection_type: open
  name: Concord Agreements Users API
  slug: open-concord-com-users-api
- collection_type: open
  name: Concord API
  slug: open-concord-com
common:
- group: operate
  href: https://artifacts.apis.io/concord-com/changelog/concord-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/concord-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/concord-com/rules/concord-com-rules.yml
  title: ''
  type: Spectral
  url: rules/concord-com-rules.yml
- group: design
  href: https://artifacts.apis.io/concord-com/json-ld/concord-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/concord-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/concord-com/vocabulary/concord-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/concord-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/concord-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/concord-com/asyncapi/concord-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/concord-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/concord-com/data-model/concord-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/concord-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/concord-com/conventions/concord-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/concord-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/concord-com/conventions/concord-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/concord-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://concord.app/legal/security
- group: design
  href: https://artifacts.apis.io/concord-com/errors/concord-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/concord-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/concord-com/conformance/concord-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/concord-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/concord-com/llms/concord-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concord-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/concord-com/mcp/concord-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/concord-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/concord-com/well-known/concord-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/concord-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/concord-com/hosts/concord-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/concord-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/concord-com/integrations/concord-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/concord-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/concord-com/vendors/concord-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/concord-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://concord.app/features/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://concord.app/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.concord.app/
- group: auth
  title: ''
  type: Security
  url: https://concord.app/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://concord.app/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://concord.app/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.concord.app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://concord.app/features/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://concord.app/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.concord.app/slack-integration-beta-installation-and-setup-instructions
- group: auth
  href: https://artifacts.apis.io/concord-com/security/concord-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/concord-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/concord-com/security/concord-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/concord-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.concord.app/blog
- group: other
  href: https://artifacts.apis.io/concord-com/capabilities/concord-com-capability-edges.yml
  title: Concord Business Capability Map
  type: CapabilityMap
  url: capabilities/concord-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/concord-com/agentic-access/concord-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/concord-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/concord-com/security/concord-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concord-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/concord-com/authentication/concord-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/concord-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.concord.app
- group: docs
  title: ''
  type: Documentation
  url: https://help.concord.app/concord-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/concordnow
- group: commercial
  href: https://artifacts.apis.io/concord-com/plans/concord-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/concord-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/concord-com/rate-limits/concord-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/concord-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/concord-com/finops/concord-com-finops.yml
  title: ''
  type: FinOps
  url: finops/concord-com-finops.yml
coverage:
  checked: '2026-12-08'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://help.concord.app/concord-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-12'
description: Concord is a contract lifecycle management (CLM) platform for creating, negotiating, redlining, e-signing, storing, and tracking agreements in one place, with unlimited electronic signatures, automated templates, approval workflows, and reporting. Concord exposes a documented REST API (base https://api.concordnow.com/api/rest/1) that lets integrators read a user's organizations, list and retrieve agreements and their attachments and members, and pull organization reports, groups, and tags. Outbound webhooks notify external systems of agreement lifecycle events (fully approved, fully signed, expired, signature provided). API key generation is offered on paid plans only.
finops:
- has_sources: true
  method: generated
  name: Concord Finops
  primary_unit: ''
  service_category: Contract Lifecycle Management
  slug: concord-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/concord-com.png
json_schemas:
- name: AgentAuthorship
  property_count: 6
  slug: concord-com-agent-authorship
- name: AgentCommentFinding
  property_count: 3
  slug: concord-com-agent-comment-finding
- name: AgentRun
  property_count: 35
  slug: concord-com-agent-run
- name: AgentVersionCoverage
  property_count: 4
  slug: concord-com-agent-version-coverage
- name: AgreementListDto
  property_count: 7
  slug: concord-com-agreement-list-dto
- name: AgreementReplacementCopy
  property_count: 2
  slug: concord-com-agreement-replacement-copy
- name: Agreement
  property_count: 154
  slug: concord-com-agreement
- name: AgreementUid
  property_count: 0
  slug: concord-com-agreement-uid
- name: AgreementVersionContent
  property_count: 15
  slug: concord-com-agreement-version-content
- name: AnswerDocument
  property_count: 7
  slug: concord-com-answer-document
- name: AnswerTextRange
  property_count: 2
  slug: concord-com-answer-text-range
- name: ApiKeyResponse
  property_count: 14
  slug: concord-com-api-key-response
- name: ApiKeyWithSecretResponse
  property_count: 15
  slug: concord-com-api-key-with-secret-response
- name: ApprovalActions
  property_count: 2
  slug: concord-com-approval-actions
- name: ApprovalDeviationFacet
  property_count: 5
  slug: concord-com-approval-deviation-facet
- name: ApprovalStep
  property_count: 19
  slug: concord-com-approval-step
- name: BulkSendColumn
  property_count: 13
  slug: concord-com-bulk-send-column
- name: BulkSendCounts
  property_count: 11
  slug: concord-com-bulk-send-counts
- name: BulkSendPerson
  property_count: 2
  slug: concord-com-bulk-send-person
- name: BulkSend
  property_count: 21
  slug: concord-com-bulk-send
- name: BulkSendSourceRef
  property_count: 3
  slug: concord-com-bulk-send-source-ref
- name: ClientEnvironment
  property_count: 8
  slug: concord-com-client-environment
- name: CommentAnchorSelector
  property_count: 0
  slug: concord-com-comment-anchor-selector
- name: CompletedUploadList
  property_count: 2
  slug: concord-com-completed-upload-list
- name: CounterpartyActions
  property_count: 4
  slug: concord-com-counterparty-actions
- name: CounterpartyFindingActions
  property_count: 3
  slug: concord-com-counterparty-finding-actions
- name: CreateExportResponse
  property_count: 1
  slug: concord-com-create-export-response
- name: CreateReportDto
  property_count: 4
  slug: concord-com-create-report-dto
- name: Createafolderrequest
  property_count: 2
  slug: concord-com-createafolderrequest
- name: Createatemporarylogoresponse
  property_count: 2
  slug: concord-com-createatemporarylogoresponse
- name: Createclauseresponse1
  property_count: 1
  slug: concord-com-createclauseresponse1
- name: CustomEmailSender
  property_count: 9
  slug: concord-com-custom-email-sender
- name: Deadline
  property_count: 36
  slug: concord-com-deadline
- name: DeleteApiKeyResponse
  property_count: 4
  slug: concord-com-delete-api-key-response
- name: DeletedId
  property_count: 1
  slug: concord-com-deleted-id
- name: DeletedResponse
  property_count: 3
  slug: concord-com-deleted-response
- name: DeskBrief
  property_count: 17
  slug: concord-com-desk-brief
- name: DeskCaseDetectedFacts
  property_count: 9
  slug: concord-com-desk-case-detected-facts
- name: DeskDetectedCodeFacts
  property_count: 19
  slug: concord-com-desk-detected-code-facts
- name: DeskEvidence
  property_count: 16
  slug: concord-com-desk-evidence
- name: DocumentRequest
  property_count: 27
  slug: concord-com-document-request
- name: DocumentSectionNode
  property_count: 10
  slug: concord-com-document-section-node
- name: DocumentStatus
  property_count: 17
  slug: concord-com-document-status
- name: Enablerequest
  property_count: 1
  slug: concord-com-enablerequest
- name: ExportListResponse
  property_count: 1
  slug: concord-com-export-list-response
- name: ExportStatusResponse
  property_count: 1
  slug: concord-com-export-status-response
- name: ExtractionJobList
  property_count: 6
  slug: concord-com-extraction-job-list
- name: ExtractionJob
  property_count: 10
  slug: concord-com-extraction-job
- name: FamilyChip
  property_count: 0
  slug: concord-com-family-chip
- name: FieldListGetDto
  property_count: 2
  slug: concord-com-field-list-get-dto
- name: FolderDto
  property_count: 8
  slug: concord-com-folder-dto
- name: FolderTreeDto
  property_count: 7
  slug: concord-com-folder-tree-dto
- name: FolderUpdateDto
  property_count: 3
  slug: concord-com-folder-update-dto
- name: FullOrganizationDto
  property_count: 26
  slug: concord-com-full-organization-dto
- name: GetBrandingSettingsresponse
  property_count: 4
  slug: concord-com-get-branding-settingsresponse
- name: GetInformationresponse
  property_count: 17
  slug: concord-com-get-informationresponse
- name: GetListactiveclausesresponse
  property_count: 2
  slug: concord-com-get-listactiveclausesresponse
- name: GetListallTagsresponse
  property_count: 1
  slug: concord-com-get-listall-tagsresponse
- name: GetListallorganizationeventsresponse
  property_count: 1
  slug: concord-com-get-listallorganizationeventsresponse
- name: GetOrganizationClauseDto
  property_count: 7
  slug: concord-com-get-organization-clause-dto
- name: GetSummaryresponse
  property_count: 11
  slug: concord-com-get-summaryresponse
- name: Getsummaryendclauseresponse
  property_count: 28
  slug: concord-com-getsummaryendclauseresponse
- name: Getsummarylastendclauseresponse
  property_count: 27
  slug: concord-com-getsummarylastendclauseresponse
- name: IdDto
  property_count: 1
  slug: concord-com-id-dto
- name: ImportDeclared
  property_count: 4
  slug: concord-com-import-declared
- name: ImportErrorListResponse
  property_count: 6
  slug: concord-com-import-error-list-response
- name: ImportReviewChange
  property_count: 12
  slug: concord-com-import-review-change
- name: ImportReviewDestination
  property_count: 0
  slug: concord-com-import-review-destination
- name: ImportReviewReviseResult
  property_count: 3
  slug: concord-com-import-review-revise-result
- name: ImportStatusResponse
  property_count: 9
  slug: concord-com-import-status-response
- name: InstantiateAgreementResponse
  property_count: 25
  slug: concord-com-instantiate-agreement-response
- name: IntakeForm
  property_count: 25
  slug: concord-com-intake-form
- name: IntakeRoutingRule
  property_count: 15
  slug: concord-com-intake-routing-rule
- name: Invitenewuserrequest
  property_count: 4
  slug: concord-com-invitenewuserrequest
- name: Invitenewuserresponse
  property_count: 1
  slug: concord-com-invitenewuserresponse
- name: ListAutomatedTemplatesresponse
  property_count: 3
  slug: concord-com-list-automated-templatesresponse
- name: LongIdDto
  property_count: 1
  slug: concord-com-long-id-dto
- name: MeetingAvailability
  property_count: 10
  slug: concord-com-meeting-availability
- name: OAuthAppResponse
  property_count: 9
  slug: concord-com-oauth-app-response
- name: ObligationActions
  property_count: 6
  slug: concord-com-obligation-actions
- name: ObligationRow
  property_count: 44
  slug: concord-com-obligation-row
- name: ObligationTermValue
  property_count: 0
  slug: concord-com-obligation-term-value
- name: OrganizationMemberListDto
  property_count: 4
  slug: concord-com-organization-member-list-dto
- name: OrganizationPostDto
  property_count: 5
  slug: concord-com-organization-post-dto
- name: OrganizationTag
  property_count: 5
  slug: concord-com-organization-tag
- name: PdfConversionRunView
  property_count: 11
  slug: concord-com-pdf-conversion-run-view
- name: PermissionCapabilityBlock
  property_count: 3
  slug: concord-com-permission-capability-block
- name: PlaybookDetail
  property_count: 26
  slug: concord-com-playbook-detail
- name: PlaybookDraftRule
  property_count: 24
  slug: concord-com-playbook-draft-rule
- name: PlaybookFindingRow
  property_count: 25
  slug: concord-com-playbook-finding-row
- name: PlaybookTestRow
  property_count: 7
  slug: concord-com-playbook-test-row
- name: PopulationLeftOutOrg
  property_count: 3
  slug: concord-com-population-left-out-org
- name: PostOrganizationClauseDto
  property_count: 3
  slug: concord-com-post-organization-clause-dto
- name: PutOrganizationClauseDto
  property_count: 4
  slug: concord-com-put-organization-clause-dto
- name: RecurrenceConfig
  property_count: 7
  slug: concord-com-recurrence-config
- name: ReleaseChange
  property_count: 0
  slug: concord-com-release-change
- name: Renewagreementrequest
  property_count: 24
  slug: concord-com-renewagreementrequest
- name: Renewagreementresponse
  property_count: 28
  slug: concord-com-renewagreementresponse
- name: ReportDto
  property_count: 5
  slug: concord-com-report-dto
- name: ReportListDto
  property_count: 3
  slug: concord-com-report-list-dto
- name: RequestFilesCount
  property_count: 3
  slug: concord-com-request-files-count
- name: RequestLogResponse
  property_count: 9
  slug: concord-com-request-log-response
- name: RequestSignaturesResponse
  property_count: 2
  slug: concord-com-request-signatures-response
- name: ResolvedRule
  property_count: 21
  slug: concord-com-resolved-rule
- name: RunApprovalCard
  property_count: 6
  slug: concord-com-run-approval-card
- name: RunEndingRefusal
  property_count: 0
  slug: concord-com-run-ending-refusal
- name: RunEndingSentence
  property_count: 2
  slug: concord-com-run-ending-sentence
- name: SandboxResetResponse
  property_count: 6
  slug: concord-com-sandbox-reset-response
- name: SandboxStatusResponse
  property_count: 7
  slug: concord-com-sandbox-status-response
- name: SignatureActions
  property_count: 3
  slug: concord-com-signature-actions
- name: SignatureField
  property_count: 25
  slug: concord-com-signature-field
- name: SignatureInfoSlot
  property_count: 2
  slug: concord-com-signature-info-slot-patch
- name: SignatureMetadataGet
  property_count: 4
  slug: concord-com-signature-metadata-get
- name: SignatureMetadataPatch
  property_count: 5
  slug: concord-com-signature-metadata-patch
- name: SigningSecretResponse
  property_count: 4
  slug: concord-com-signing-secret-response
- name: SubscriptionDto
  property_count: 7
  slug: concord-com-subscription-dto
- name: TaskCommentDelivery
  property_count: 0
  slug: concord-com-task-comment-delivery
- name: TaskDeskFacts
  property_count: 14
  slug: concord-com-task-desk-facts
- name: TaskRequestView
  property_count: 8
  slug: concord-com-task-request-view
- name: Task
  property_count: 50
  slug: concord-com-task
- name: TemplateResponse
  property_count: 25
  slug: concord-com-template-response
- name: TermMoveItem
  property_count: 11
  slug: concord-com-term-move-item
- name: ThumbnailRef
  property_count: 2
  slug: concord-com-thumbnail-ref
- name: UpdateUserGroupDto
  property_count: 3
  slug: concord-com-update-user-group-dto
- name: Updatesummarylastendclauserequest
  property_count: 25
  slug: concord-com-updatesummarylastendclauserequest
- name: UploadList
  property_count: 4
  slug: concord-com-upload-list
- name: Upload
  property_count: 8
  slug: concord-com-upload
- name: UseanAutomatedTemplaterequest
  property_count: 11
  slug: concord-com-usean-automated-templaterequest
- name: UseanAutomatedTemplateresponse
  property_count: 3
  slug: concord-com-usean-automated-templateresponse
- name: UserGroupDto
  property_count: 6
  slug: concord-com-user-group-dto
- name: UserGroupPostDto
  property_count: 2
  slug: concord-com-user-group-post-dto
- name: UserOrganizationDto
  property_count: 11
  slug: concord-com-user-organization-dto
- name: UserSettingsGetDto
  property_count: 12
  slug: concord-com-user-settings-get-dto
- name: V1AgentTextNote
  property_count: 7
  slug: concord-com-v1-agent-text-note
- name: V1AnswerDocument
  property_count: 7
  slug: concord-com-v1-answer-document
- name: V1OrganizationTag
  property_count: 5
  slug: concord-com-v1-organization-tag
- name: V1TaskCommentDelivery
  property_count: 0
  slug: concord-com-v1-task-comment-delivery
- name: V1TaskRequestView
  property_count: 8
  slug: concord-com-v1-task-request-view
- name: WebHookIntegrationCreate
  property_count: 5
  slug: concord-com-web-hook-integration-create
- name: WebHookIntegrationGet
  property_count: 9
  slug: concord-com-web-hook-integration-get
- name: WebHooksIntegrationsList
  property_count: 2
  slug: concord-com-web-hooks-integrations-list
- name: WorkspaceTag
  property_count: 0
  slug: concord-com-workspace-tag
jsonld:
- class_count: 120
  name: Concord Com Context
  property_count: 233
  slug: concord-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.concord.app over HTTP.
  name: Concord MCP Server
  slug: concord-com
modified: '2026-10-06'
name: Concord
nav: Providers
network: true
overview: 'Concord publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 76 APIs, including Agreement API, Agreement Versions API, Automated Template API, and 73 more. Tagged areas include Contract Management, Contract Lifecycle Management, Contracts, Agreements, and E-Signature.


  The Concord catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Concord''s developer surface includes changelog, support, pricing, getting-started guide, engineering blog, authentication, documentation, and 34 more developer resources.'
plans:
- name: Concord Plans Pricing
  plan_count: 3
  slug: concord-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Concord Rate Limits
  slug: concord-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Concord API Rules
  rule_count: 67
  severity_counts:
    error: 42
    hint: 0
    info: 13
    warn: 12
  slug: concord-com-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 56.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.15
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 14.7
      total: 75
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/concord-com/concord-com-2026-07-25T210223.png
security:
- kind: authentication
  name: Concord Authentication
  slug: concord-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Concord Domain Security
  slug: concord-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Concord Vulnerability Disclosure
  slug: concord-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Concord Trust Center
  slug: concord-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: concord-com-create-and-list-companies
  slug: concord-com-create-and-list-companies
  url: https://artifacts.apis.io/concord-com/skills/concord-com-create-and-list-companies.md
- name: concord-com-create-document-and-list-ai-suggestions
  slug: concord-com-create-document-and-list-ai-suggestions
  url: https://artifacts.apis.io/concord-com/skills/concord-com-create-document-and-list-ai-suggestions.md
- name: concord-com-create-organization
  slug: concord-com-create-organization
  url: https://artifacts.apis.io/concord-com/skills/concord-com-create-organization.md
- name: concord-com-org-webhooks-setup
  slug: concord-com-org-webhooks-setup
  url: https://artifacts.apis.io/concord-com/skills/concord-com-org-webhooks-setup.md
slug: concord-com
tags:
- Contract Management
- Contract Lifecycle Management
- Contracts
- Agreements
- E-Signature
- Document Management
- Legal
- Workflows
website: https://www.concord.app
---
