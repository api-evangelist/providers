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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: templated
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing access control to resources
  name: Nexla Access Control API
  slug: nexla-access-control-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing all requests made by users without permissions.
  name: Nexla Approval Requests API
  slug: nexla-approval-requests-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing asynchronous tasks.
  name: Nexla Async Tasks API
  slug: nexla-async-tasks-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for reviewing the change history of resources.
  name: Nexla Audit Logs API
  slug: nexla-audit-logs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Bulk Evaluation API from Nexla — 1 operation(s) for bulk evaluation.
  name: Nexla Bulk Evaluation API
  slug: nexla-bulk-evaluation-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Bulk Query API from Nexla — 1 operation(s) for bulk query.
  name: Nexla Bulk Query API
  slug: nexla-bulk-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Clear Dataset Cache API from Nexla — 1 operation(s) for clear dataset cache.
  name: Nexla Clear Dataset Cache API
  slug: nexla-clear-dataset-cache-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Clear Token Cache API from Nexla — 1 operation(s) for clear token cache.
  name: Nexla Clear Token Cache API
  slug: nexla-clear-token-cache-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Code API from Nexla — 2 operation(s) for code.
  name: Nexla Code API
  slug: nexla-code-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Code containers are a general-purpose resource in the platform for storing user-defined functions that can be referenced by different modules for different purposes. These containers can either hold t
  name: Nexla Code Containers API
  slug: nexla-code-containers-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The credential-mappings API from Nexla — 2 operation(s) for credential-mappings.
  name: Nexla Credential Mappings API
  slug: nexla-credential-mappings-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing data credentials.
  name: Nexla Credentials API
  slug: nexla-credentials-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing custom runtimes.
  name: Nexla Custom Runtimes API
  slug: nexla-custom-runtimes-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Data Maps API from Nexla — 4 operation(s) for data maps.
  name: Nexla Data Maps API
  slug: nexla-data-maps-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing data sinks. Note that Destinations on the Nexla UI are aliased as `data_sinks` in the Nexla API reference model, so all endpoints and responses use the term `data_sinks` instea
  name: Nexla Destinations (Data Sinks) API
  slug: nexla-destinations-data-sinks-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Docs API from Nexla — 1 operation(s) for docs.
  name: Nexla Docs API
  slug: nexla-docs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Flow API from Nexla — 2 operation(s) for flow.
  name: Nexla Flow API
  slug: nexla-flow-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing flows.
  name: Nexla Flows API
  slug: nexla-flows-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The gateway API from Nexla — 11 operation(s) for gateway.
  name: Nexla Gateway API
  slug: nexla-gateway-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for requesting AI recommendations for documentation.
  name: Nexla Gen AI Recommendations API
  slug: nexla-gen-ai-recommendations-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Genai Codegen API from Nexla — 1 operation(s) for genai codegen.
  name: Nexla Genai Codegen API
  slug: nexla-genai-codegen-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The GenAI Configs API from Nexla — 1 operation(s) for genai configs.
  name: Nexla GenAI Configs API
  slug: nexla-genai-configs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The GenAI Configuration API from Nexla — 1 operation(s) for genai configuration.
  name: Nexla GenAI Configuration API
  slug: nexla-genai-configuration-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing GenAI configurations.
  name: Nexla GenAI Configurations API
  slug: nexla-genai-configurations-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Genai Dsl Transform API from Nexla — 1 operation(s) for genai dsl transform.
  name: Nexla Genai Dsl Transform API
  slug: nexla-genai-dsl-transform-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Genai Transform API from Nexla — 1 operation(s) for genai transform.
  name: Nexla Genai Transform API
  slug: nexla-genai-transform-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Generate Document API from Nexla — 2 operation(s) for generate document.
  name: Nexla Generate Document API
  slug: nexla-generate-document-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The health API from Nexla — 5 operation(s) for health.
  name: Nexla Health API
  slug: nexla-health-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Health Check API from Nexla — 2 operation(s) for health check.
  name: Nexla Health Check API
  slug: nexla-health-check-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Initialize API from Nexla — 1 operation(s) for initialize.
  name: Nexla Initialize API
  slug: nexla-initialize-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Rate limit endpoints
  name: Nexla Limits API
  slug: nexla-limits-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The List Dataset Cache API from Nexla — 1 operation(s) for list dataset cache.
  name: Nexla List Dataset Cache API
  slug: nexla-list-dataset-cache-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The List Models API from Nexla — 1 operation(s) for list models.
  name: Nexla List Models API
  slug: nexla-list-models-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Lookup Enrich API from Nexla — 1 operation(s) for lookup enrich.
  name: Nexla Lookup Enrich API
  slug: nexla-lookup-enrich-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Marketing Chat API from Nexla — 1 operation(s) for marketing chat.
  name: Nexla Marketing Chat API
  slug: nexla-marketing-chat-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing the marketplace domains and items.
  name: Nexla Marketplace API
  slug: nexla-marketplace-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Mcp API from Nexla — 2 operation(s) for mcp.
  name: Nexla MCP API
  slug: nexla-mcp-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The mcp-config API from Nexla — 3 operation(s) for mcp-config.
  name: Nexla MCP Config API
  slug: nexla-mcp-config-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Mcp Query API from Nexla — 1 operation(s) for mcp query.
  name: Nexla Mcp Query API
  slug: nexla-mcp-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The MCP Tools API from Nexla — 6 operation(s) for mcp tools.
  name: Nexla MCP Tools API
  slug: nexla-mcp-tools-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for retrieving metrics.
  name: Nexla Metrics API
  slug: nexla-metrics-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Nexla Admin Api API from Nexla — 1 operation(s) for nexla admin api.
  name: Nexla Admin API
  slug: nexla-nexla-admin-api-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing Nexsets. Note that Nexsets on the Nexla UI are aliased as `data_sets` in the Nexla API reference model, so all endpoints and responses use the term `data_sets` instead of `nexs
  name: Nexla Nexsets (Data Sets) API
  slug: nexla-nexsets-data-sets-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing notifications.
  name: Nexla Notifications API
  slug: nexla-notifications-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing organization authentication configurations.
  name: Nexla Org authentication configs API
  slug: nexla-org-authentication-configs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing the user's organization.
  name: Nexla Organizations API
  slug: nexla-organizations-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Private Query API from Nexla — 1 operation(s) for private query.
  name: Nexla Private Query API
  slug: nexla-private-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing projects.
  name: Nexla Projects API
  slug: nexla-projects-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing quarantine settings.
  name: Nexla Quarantine Settings API
  slug: nexla-quarantine-settings-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Query API from Nexla — 1 operation(s) for query.
  name: Nexla Query API
  slug: nexla-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The receipts API from Nexla — 2 operation(s) for receipts.
  name: Nexla Receipts API
  slug: nexla-receipts-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Search Nexsets API from Nexla — 1 operation(s) for search nexsets.
  name: Nexla Search Nexsets API
  slug: nexla-search-nexsets-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for approving self-signup requests.
  name: Nexla Self Sign-Up Admin API
  slug: nexla-self-sign-up-admin-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for self-signup and verification.
  name: Nexla Self Sign-Up API
  slug: nexla-self-sign-up-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: 'Operations for managing your Nexla session programmatically. > Note: Unless unavoidable, we recommend starting your session from the Nexla UI and using the `Nexla Session Token` from the Nexla UI as t'
  name: Nexla Session Management API
  slug: nexla-session-management-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The sessions API from Nexla — 5 operation(s) for sessions.
  name: Nexla Sessions API
  slug: nexla-sessions-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing data sources.
  name: Nexla Sources API
  slug: nexla-sources-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Struct Extraction API from Nexla — 1 operation(s) for struct extraction.
  name: Nexla Struct Extraction API
  slug: nexla-struct-extraction-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing teams.
  name: Nexla Teams API
  slug: nexla-teams-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The tools API from Nexla — 10 operation(s) for tools.
  name: Nexla Tools API
  slug: nexla-tools-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing reusable attribute and record transforms.
  name: Nexla Transforms API
  slug: nexla-transforms-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The usage API from Nexla — 4 operation(s) for usage.
  name: Nexla Usage API
  slug: nexla-usage-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The User Settings API from Nexla — 1 operation(s) for user settings.
  name: Nexla User Settings API
  slug: nexla-user-settings-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing user settings.
  name: Nexla Users API
  slug: nexla-users-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-filters API from Nexla — 3 operation(s) for v2-filters.
  name: Nexla V2 Filters API
  slug: nexla-v2-filters-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-nexset-info API from Nexla — 2 operation(s) for v2-nexset-info.
  name: Nexla V2 Nexset Info API
  slug: nexla-v2-nexset-info-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-query API from Nexla — 3 operation(s) for v2-query.
  name: Nexla V2 Query API
  slug: nexla-v2-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-skills API from Nexla — 3 operation(s) for v2-skills.
  name: Nexla V2 Skills API
  slug: nexla-v2-skills-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for sending events to the Nexla `webhook` connector.
  name: Nexla Webhooks API
  slug: nexla-webhooks-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The .well Known API from Nexla — 2 operation(s) for .well known.
  name: Nexla .well Known API
  slug: nexla-well-known-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Datasets API from Nexla — 1 operation(s) for datasets.
  name: Nexla Datasets API
  slug: nexla-datasets-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Tool Sets API from Nexla — 19 operation(s) for tool sets.
  name: Nexla Tool Sets API
  slug: nexla-tool-sets-api
artifact_total: 85
asyncapis:
- description: ''
  name: Nexla Webhooks
  slug: nexla-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nexla/capabilities/nexla-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nexla-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nexla/overlays/nexla-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexla-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nexla/overlays/nexla-genai-mcpaas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexla-genai-mcpaas-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nexla/security/nexla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexla/security/nexla-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nexla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexla/security/nexla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexla.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nexla.com/dev-guides/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexla.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexla.com/reference/nexla-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexla.com/user-guides/get-started/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://nexla.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://nexla.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexla-opensource
- group: commercial
  title: ''
  type: Pricing
  url: https://nexla.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dataops.nexla.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexla.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexla.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://nexla.com/data-security/
- group: agent
  href: https://artifacts.apis.io/nexla/llms/nexla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexla-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexla/mcp/nexla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexla-mcp.yml
- group: build
  href: https://artifacts.apis.io/nexla/packages/nexla-packages.yml
  title: ''
  type: Packages
  url: packages/nexla-packages.yml
- group: build
  href: https://artifacts.apis.io/nexla/packages/nexla-packages.yml
  title: ''
  type: SDKs
  url: packages/nexla-packages.yml
- group: build
  href: https://artifacts.apis.io/nexla/cli/nexla-cli.yml
  title: ''
  type: CLI
  url: cli/nexla-cli.yml
- group: design
  href: https://artifacts.apis.io/nexla/components/nexla-components.yml
  title: ''
  type: Components
  url: components/nexla-components.yml
- group: auth
  href: https://artifacts.apis.io/nexla/authentication/nexla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexla-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexla/conventions/nexla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexla-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexla/errors/nexla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexla/data-model/nexla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexla-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexla/lifecycle/nexla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nexla/conformance/nexla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexla-conformance.yml
- group: operate
  href: https://artifacts.apis.io/nexla/changelog/nexla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexla-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nexla/rate-limits/nexla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexla/plans/nexla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexla-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nexla/well-known/nexla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexla-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nexla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexla/asyncapi/nexla-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nexla-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/nexla/terms/nexla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexla/privacy/nexla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexla/compliance/nexla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nexla-compliance.yml
- group: other
  href: https://artifacts.apis.io/nexla/eligibility/nexla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexla-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nexla/data-license/nexla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexla-data-license.yml
created: '2026-08-26'
description: 'Nexla is an enterprise data integration and AI-data platform, founded in 2016 and headquartered in San Mateo, California. Its core abstraction is the Nexset — a logical, schema-aware, bi-directionally usable data product that Nexla generates automatically from any connected system. The platform spans ETL/ELT, streaming and CDC, API ingestion and delivery, RAG pipelines and, since 2026, an MCP Tools layer (MCP Studio, MCP Gateway, Agentic Probe) that turns governed Nexsets into task-scoped MCP servers for AI agents. Nexla exposes two public machine-readable contracts: a 274-operation OpenAPI 3.1 REST API covering flows, sources, Nexsets, sinks, credentials, transforms, projects, teams, organizations, access control, notifications, audit logs and metrics; and a 131-operation OpenAPI 3.1 GenAI (RAG + MCPaaS) API covering agentic RAG, nexset filters, skills, tools, toolsets, MCP gateway and audit receipts. First-party clients ship as a Python SDK, a TypeScript/JS SDK, a React embedding
  SDK and a Python CLI. Nexla is SOC 2 Type II, HIPAA, GDPR and CCPA compliant.'
finops:
- has_sources: true
  method: derived
  name: Nexla Finops
  primary_unit: ''
  service_category: ''
  slug: nexla-finops
  template: true
image: https://cdn.nexla.io/ui/assets/brand/v2/nexla-logo-color-portrait.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api-genai.nexla.io over streamable HTTP requiring an API key.
  name: Nexla MCP Server (MCP Tools / MCPaaS)
  slug: nexla-mcp-server-mcp-tools-mcpaas
modified: '2026-09-16'
name: Nexla
nav: Providers
network: true
overview: 'Nexla publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Access Control API, Approval Requests API, Async Tasks API, and 69 more. Tagged areas include Company, Data Integration, Data Engineering, ETL, and ELT.


  The Nexla catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nexla''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Nexla Plans Pricing
  plan_count: 3
  slug: nexla-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Nexla Rate Limits
  slug: nexla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nexla API Rules
  rule_count: 60
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 15
  slug: nexla-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.67
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 73.2
    discoverability: 68.3
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 66.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 72
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/nexla/nexla-2026-09-02T150748.png
security:
- kind: authentication
  name: Nexla Authentication
  slug: nexla-authentication
  summary_line: http/apiKey · 6 schemes
- kind: domain-security
  name: Nexla Domain Security
  slug: nexla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexla Vulnerability Disclosure
  slug: nexla-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nexla Trust Center
  slug: nexla-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR, CCPA
skill_count: 3
skills:
- name: nexla-build-a-data-flow
  slug: nexla-build-a-data-flow
- name: nexla-monitor-and-triage-a-flow
  slug: nexla-monitor-and-triage-a-flow
- name: nexla-publish-a-governed-mcp-server
  slug: nexla-publish-a-governed-mcp-server
slug: nexla
tags:
- Company
- Data Integration
- Data Engineering
- ETL
- ELT
- Data Products
- Streaming
- Change Data Capture
- Data Governance
- Artificial Intelligence
- RAG
- MCP
- Agent Tools
- Data Pipeline
- Connectors
website: https://nexla.com/
---
