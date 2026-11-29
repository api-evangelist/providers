---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 171
  human_in_the_loop: 10
  name: Integration.app (Membrane) Agentic Access
  operation_count: 303
  slug: integration-app-agentic-access
  summary_line: 303 operations · 171 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Actions API from Integration.app (Membrane) — 2 operation(s) for actions.
  name: Integration.app (Membrane) Actions API
  slug: integration-app-actions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The App Event Subscriptions API from Integration.app (Membrane) — 2 operation(s) for app event subscriptions.
  name: Integration.app (Membrane) App Event Subscriptions API
  slug: integration-app-app-event-subscriptions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Connections API from Integration.app (Membrane) — 7 operation(s) for connections.
  name: Integration.app (Membrane) Connections API
  slug: integration-app-connections-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Connectors API from Integration.app (Membrane) — 3 operation(s) for connectors.
  name: Integration.app (Membrane) Connectors API
  slug: integration-app-connectors-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Customers API from Integration.app (Membrane) — 2 operation(s) for customers.
  name: Integration.app (Membrane) Customers API
  slug: integration-app-customers-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Data Collections API from Integration.app (Membrane) — 2 operation(s) for data collections.
  name: Integration.app (Membrane) Data Collections API
  slug: integration-app-data-collections-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The External Event Subscriptions API from Integration.app (Membrane) — 2 operation(s) for external event subscriptions.
  name: Integration.app (Membrane) External Event Subscriptions API
  slug: integration-app-external-event-subscriptions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Field Mappings API from Integration.app (Membrane) — 2 operation(s) for field mappings.
  name: Integration.app (Membrane) Field Mappings API
  slug: integration-app-field-mappings-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Flow Runs API from Integration.app (Membrane) — 5 operation(s) for flow runs.
  name: Integration.app (Membrane) Flow Runs API
  slug: integration-app-flow-runs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Flows API from Integration.app (Membrane) — 2 operation(s) for flows.
  name: Integration.app (Membrane) Flows API
  slug: integration-app-flows-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Integrations API from Integration.app (Membrane) — 2 operation(s) for integrations.
  name: Integration.app (Membrane) Integrations API
  slug: integration-app-integrations-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Logs API from Integration.app (Membrane) — 3 operation(s) for logs.
  name: Integration.app (Membrane) Logs API
  slug: integration-app-logs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Public API from Integration.app (Membrane) — 3 operation(s) for public.
  name: Integration.app (Membrane) Public API
  slug: integration-app-public-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Search API from Integration.app (Membrane) — 2 operation(s) for search.
  name: Integration.app (Membrane) Search API
  slug: integration-app-search-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Sessions API from Integration.app (Membrane) — 4 operation(s) for sessions.
  name: Integration.app (Membrane) Sessions API
  slug: integration-app-sessions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Act API from Integration.app (Membrane) — 1 operation(s) for act.
  name: Integration.app (Membrane) Act API
  slug: integration-app-act-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ActionRunLogs API from Integration.app (Membrane) — 3 operation(s) for actionrunlogs.
  name: Integration.app (Membrane) Action Run Logs API
  slug: integration-app-actionrunlogs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The AppDataSchemas API from Integration.app (Membrane) — 6 operation(s) for appdataschemas.
  name: Integration.app (Membrane) App Data Schemas API
  slug: integration-app-appdataschemas-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The AppEventLogRecords API from Integration.app (Membrane) — 2 operation(s) for appeventlogrecords.
  name: Integration.app (Membrane) App Event Log Records API
  slug: integration-app-appeventlogrecords-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The AppEventTypes API from Integration.app (Membrane) — 7 operation(s) for appeventtypes.
  name: Integration.app (Membrane) App Event Types API
  slug: integration-app-appeventtypes-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AppsUniverse API from Integration.app (Membrane) — 1 operation(s) for appsuniverse.
  name: Integration.app (Membrane) Apps Universe API
  slug: integration-app-appsuniverse-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Checkpoints API from Integration.app (Membrane) — 4 operation(s) for checkpoints.
  name: Integration.app (Membrane) Checkpoints API
  slug: integration-app-checkpoints-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ConnectedProducts API from Integration.app (Membrane) — 3 operation(s) for connectedproducts.
  name: Integration.app (Membrane) Connected Products API
  slug: integration-app-connectedproducts-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 0
  description: The ConnectorsUniverse API from Integration.app (Membrane) — 1 operation(s) for connectorsuniverse.
  name: Integration.app (Membrane) Connectors Universe API
  slug: integration-app-connectorsuniverse-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The DataLinkTables API from Integration.app (Membrane) — 7 operation(s) for datalinktables.
  name: Integration.app (Membrane) Data Link Tables API
  slug: integration-app-datalinktables-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExportMembraneInterfaces API from Integration.app (Membrane) — 1 operation(s) for exportmembraneinterfaces.
  name: Integration.app (Membrane) Export Membrane Interfaces API
  slug: integration-app-exportmembraneinterfaces-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalApiLogs API from Integration.app (Membrane) — 1 operation(s) for externalapilogs.
  name: Integration.app (Membrane) External API Logs API
  slug: integration-app-externalapilogs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalEventLogRecords API from Integration.app (Membrane) — 3 operation(s) for externaleventlogrecords.
  name: Integration.app (Membrane) External Event Log Records API
  slug: integration-app-externaleventlogrecords-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalEventPulls API from Integration.app (Membrane) — 4 operation(s) for externaleventpulls.
  name: Integration.app (Membrane) External Event Pulls API
  slug: integration-app-externaleventpulls-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalEventTypes API from Integration.app (Membrane) — 8 operation(s) for externaleventtypes.
  name: Integration.app (Membrane) External Event Types API
  slug: integration-app-externaleventtypes-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Files API from Integration.app (Membrane) — 1 operation(s) for files.
  name: Integration.app (Membrane) Files API
  slug: integration-app-files-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ImportMembraneInterfaces API from Integration.app (Membrane) — 1 operation(s) for importmembraneinterfaces.
  name: Integration.app (Membrane) Import Membrane Interfaces API
  slug: integration-app-importmembraneinterfaces-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The IncomingWebhooksReader API from Integration.app (Membrane) — 3 operation(s) for incomingwebhooksreader.
  name: Integration.app (Membrane) Incoming Webhooks Reader API
  slug: integration-app-incomingwebhooksreader-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The OrgWorkspaces API from Integration.app (Membrane) — 6 operation(s) for orgworkspaces.
  name: Integration.app (Membrane) Org Workspaces API
  slug: integration-app-orgworkspaces-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The OrgWorkspacesTransfer API from Integration.app (Membrane) — 1 operation(s) for orgworkspacestransfer.
  name: Integration.app (Membrane) Org Workspaces Transfer API
  slug: integration-app-orgworkspacestransfer-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Packages API from Integration.app (Membrane) — 9 operation(s) for packages.
  name: Integration.app (Membrane) Packages API
  slug: integration-app-packages-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The PackagesUniverse API from Integration.app (Membrane) — 1 operation(s) for packagesuniverse.
  name: Integration.app (Membrane) Packages Universe API
  slug: integration-app-packagesuniverse-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Tools API from Integration.app (Membrane) — 2 operation(s) for tools.
  name: Integration.app (Membrane) Tools API
  slug: integration-app-tools-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Universe API from Integration.app (Membrane) — 1 operation(s) for universe.
  name: Integration.app (Membrane) Universe API
  slug: integration-app-universe-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The WorkspaceElementsSearch API from Integration.app (Membrane) — 2 operation(s) for workspaceelementssearch.
  name: Integration.app (Membrane) Workspace Elements Search API
  slug: integration-app-workspaceelementssearch-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Data links API from Integration.app (Membrane) — 2 operation(s) for data links.
  name: Integration.app (Membrane) Data links API
  slug: integration-app-data-links-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Data Sources API from Integration.app (Membrane) — 8 operation(s) for data sources.
  name: Integration.app (Membrane) Data Sources API
  slug: integration-app-data-sources-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The External Apps API from Integration.app (Membrane) — 2 operation(s) for external apps.
  name: Integration.app (Membrane) External Apps API
  slug: integration-app-external-apps-api
artifact_total: 72
asyncapis:
- description: ''
  name: Integration App Webhooks
  slug: integration-app-webhooks
collections:
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions API
  slug: open-integration-app-actions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions App Event Subscriptions API
  slug: open-integration-app-app-event-subscriptions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Connections API
  slug: open-integration-app-connections-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Connectors API
  slug: open-integration-app-connectors-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Customers API
  slug: open-integration-app-customers-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Data Collections API
  slug: open-integration-app-data-collections-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions External Event Subscriptions API
  slug: open-integration-app-external-event-subscriptions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Field Mappings API
  slug: open-integration-app-field-mappings-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Flow Runs API
  slug: open-integration-app-flow-runs-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Flows API
  slug: open-integration-app-flows-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Integrations API
  slug: open-integration-app-integrations-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Logs API
  slug: open-integration-app-logs-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Public API
  slug: open-integration-app-public-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Search API
  slug: open-integration-app-search-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Sessions API
  slug: open-integration-app-sessions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform API
  slug: open-integration-app
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/integrationapp-membrane/overview
- group: commercial
  href: https://artifacts.apis.io/integration-app/finops/integration-app-finops.yml
  title: ''
  type: FinOps
  url: finops/integration-app-finops.yml
- group: other
  href: https://artifacts.apis.io/integration-app/capabilities/integration-app-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/integration-app-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://getmembrane.com/
- group: build
  href: https://artifacts.apis.io/integration-app/packages/integration-app-packages.yml
  title: ''
  type: Packages
  url: packages/integration-app-packages.yml
- group: build
  href: https://artifacts.apis.io/integration-app/packages/integration-app-packages.yml
  title: ''
  type: SDKs
  url: packages/integration-app-packages.yml
- group: build
  href: https://artifacts.apis.io/integration-app/cli/integration-app-cli.yml
  title: ''
  type: CLI
  url: cli/integration-app-cli.yml
- group: design
  href: https://artifacts.apis.io/integration-app/components/integration-app-components.yml
  title: ''
  type: Components
  url: components/integration-app-components.yml
- group: agent
  href: https://artifacts.apis.io/integration-app/mcp/integration-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/integration-app-mcp.yml
- group: build
  href: https://artifacts.apis.io/integration-app/mcp/integration-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/integration-app-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/integration-app/a2a/integration-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/integration-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/integration-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/integration-app/llms/integration-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/integration-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/integration-app/well-known/integration-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/integration-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/integration-app/overlays/integration-app-membrane-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/integration-app-membrane-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/integration-app/conventions/integration-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/integration-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/integration-app/errors/integration-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/integration-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/integration-app/data-model/integration-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/integration-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/integration-app/lifecycle/integration-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/integration-app-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/integration-app/lifecycle/integration-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/integration-app-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/integration-app/changelog/integration-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/integration-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/integration-app/conformance/integration-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/integration-app-conformance.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/conformance/integration-app-conformance.yml
  title: ''
  type: Compliance
  url: conformance/integration-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/integration-app/asyncapi/integration-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/integration-app-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/integration-app/rate-limits/integration-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/integration-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/integration-app/plans/integration-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/integration-app-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/integration-app/sandbox/integration-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/integration-app-sandbox.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getmembrane.com/docs/getting-started/overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.getmembrane.com/docs/getting-started/quickstart-agent
- group: operate
  title: ''
  type: Support
  url: https://docs.getmembrane.com/docs/support
- group: agent
  href: https://artifacts.apis.io/integration-app/agentic-access/integration-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/integration-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/security/integration-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/integration-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/security/integration-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integration-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/authentication/integration-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/integration-app-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://getmembrane.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getmembrane.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getmembrane.com/reference/overview/authentication
- group: company
  title: ''
  type: Blog
  url: https://getmembrane.com/articles
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.getmembrane.com
- group: start
  title: ''
  type: Signup
  url: https://console.getmembrane.com
- group: start
  title: ''
  type: Login
  url: https://console.getmembrane.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmembrane.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getmembrane.com
- group: commercial
  title: ''
  type: Privacy
  url: https://getmembrane.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmembrane.com/terms-and-conditions
- group: company
  title: ''
  type: About
  url: https://getmembrane.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/membrane
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/membranehq
- group: other
  title: ''
  type: X
  url: https://x.com/membrane_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getmembrane
created: '2026-03-27'
description: Integration.app, now operating as Membrane (getmembrane.com), is an agentic integration infrastructure platform that lets AI agents, products, and internal tools connect with 100,000+ applications through a unified interface. It exposes integrations via API, CLI, SDK, MCP servers, and embedded UI, with managed authentication, observability, self-hosting, and enterprise compliance (SOC 2 Type II, GDPR).
finops:
- has_sources: true
  method: derived
  name: Integration.app (Membrane) Finops
  primary_unit: ''
  service_category: ''
  slug: integration-app-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/integration-app.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getmembrane.com over HTTP requiring OAuth.
  name: Integration.app (Membrane) MCP Server
  slug: membrane-integrate-anything
modified: '2026-09-13'
name: Integration.app (Membrane)
nav: Providers
network: true
overview: 'Integration.app (Membrane) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Actions API, App Event Subscriptions API, Connections API, and 40 more. Tagged areas include Agentic Integrations, AI Agents, Connectors, Embedded Integrations, and Embedded iPaaS.


  The Integration.app (Membrane) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Integration.app (Membrane)''s developer surface includes CLI, changelog, sandbox, getting-started guide, quickstart, support, authentication, and 43 more developer resources.'
plans:
- name: Integration.app (Membrane) Plans Pricing
  plan_count: 0
  slug: integration-app-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 16
  name: Integration.app (Membrane) Rate Limits
  slug: integration-app-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Integration.app (Membrane) API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: integration-app-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.34
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 86.9
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/integration-app/integration-app-2026-06-20T183430.png
security:
- kind: authentication
  name: Integration.app (Membrane) Authentication
  slug: integration-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Integration.app (Membrane) Domain Security
  slug: integration-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Integration.app (Membrane) Trust Center
  slug: integration-app-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: integrate-anything
  slug: integration-app-integrate-anything
- name: integration-development
  slug: integration-app-integration-development
- name: Membrane
  slug: integration-app-membrane
slug: integration-app
tags:
- Agentic Integrations
- AI Agents
- Connectors
- Embedded Integrations
- Embedded iPaaS
- Integration Marketplace
- MCP
- Self-Hosting
- Unified API
- A2A
website: https://getmembrane.com/
---
