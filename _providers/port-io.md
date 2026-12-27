---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 0
  name: Port Agentic Access
  operation_count: 128
  slug: port-io-agentic-access
  summary_line: 128 operations · 80 acting
api_count: 3
apis:
- description: Endpoints to create, read, update, and delete blueprints - the schemas that define an organization's data model in the Port catalog (services, environments, AI agents, cloud resources, etc.).
  name: Port Blueprints API
  slug: blueprints
- description: Endpoints to create, search, update, and delete entities (instances of a blueprint) in the Port catalog, plus bulk operations and relations.
  name: Port Entities API
  slug: entities
- description: Endpoints to manage self-service actions on blueprints and entities - day-2 operations, scaffolding, and workflows that developers run from the Port UI or programmatically.
  name: Port Actions API
  slug: actions
- description: Endpoints to trigger action runs, fetch their status and logs, post progress updates from external runners, and approve or reject pending runs.
  name: Port Action Runs API
  slug: action-runs
- description: Endpoints to define and orchestrate multi-step workflows that chain Port actions, integration runs, and approvals.
  name: Port Workflows API
  slug: workflows
- description: Endpoints to manage scorecards (production readiness, security, SLO compliance, etc.) and query scores per entity.
  name: Port Scorecards API
  slug: scorecards
- description: Endpoints to register, configure, and ingest data from Port integrations (Ocean), including resync, mapping configuration, and integration lifecycle.
  name: Port Integrations API
  slug: integrations
- description: Endpoints to register webhook subscriptions and to receive inbound webhook events from upstream systems for ingestion into the Port catalog.
  name: Port Webhooks API
  slug: webhooks
- description: Endpoints to manage teams, users, roles, and team-membership for the Port organization.
  name: Port Teams and Users API
  slug: teams-users
- description: Endpoints to query Port audit logs for catalog, action, integration, and administrative events.
  name: Port Audit API
  slug: audit
- description: Endpoints to manage AI agents, prompts, memory, and LLM-driven capabilities embedded in the Port platform.
  name: Port AI and LLM Management API
  slug: ai-agents
- description: Endpoints to manage portal pages, apps, and plugin extensions that compose the developer-facing surface of the Port IDP.
  name: Port Pages, Apps, and Plugins API
  slug: pages
- description: Open-source framework used to build Port integrations that ingest data from third-party systems into the catalog. Maintained at github.com/port-labs/ocean.
  name: Port Ocean Integration Framework
  slug: ocean
- baseURL: https://api.port.io
  baseurl_source: declared
  description: Manage blueprint definitions in the software catalog.
  name: Port Blueprints API
  slug: port-io-blueprints-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: Manage catalog entities created from blueprints.
  name: Port Entities API
  slug: port-io-entities-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Action Runs API from Port — 6 operation(s) for action runs.
  name: Port Action Runs API
  slug: port-io-action-runs-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Actions API from Port — 5 operation(s) for actions.
  name: Port Actions API
  slug: port-io-actions-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The AI API from Port — 1 operation(s) for ai.
  name: Port AI API
  slug: port-io-ai-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Apps API from Port — 3 operation(s) for apps.
  name: Port Apps API
  slug: port-io-apps-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Audit API from Port — 1 operation(s) for audit.
  name: Port Audit API
  slug: port-io-audit-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Authentication / Authorization API from Port — 2 operation(s) for authentication / authorization.
  name: Port Authentication / Authorization API
  slug: port-io-authentication-authorization-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Folders API from Port — 2 operation(s) for folders.
  name: Port Folders API
  slug: port-io-folders-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Integrations API from Port — 4 operation(s) for integrations.
  name: Port Integrations API
  slug: port-io-integrations-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Migrations API from Port — 3 operation(s) for migrations.
  name: Port Migrations API
  slug: port-io-migrations-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Organization API from Port — 3 operation(s) for organization.
  name: Port Organization API
  slug: port-io-organization-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Pages API from Port — 8 operation(s) for pages.
  name: Port Pages API
  slug: port-io-pages-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Scorecard Groups API from Port — 3 operation(s) for scorecard groups.
  name: Port Scorecard Groups API
  slug: port-io-scorecard-groups-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Scorecards API from Port — 3 operation(s) for scorecards.
  name: Port Scorecards API
  slug: port-io-scorecards-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Teams API from Port — 2 operation(s) for teams.
  name: Port Teams API
  slug: port-io-teams-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Users API from Port — 5 operation(s) for users.
  name: Port Users API
  slug: port-io-users-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Webhook API from Port — 3 operation(s) for webhook.
  name: Port Webhook API
  slug: port-io-webhook-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Billing API from Port, for billing.
  name: Port Billing API
  slug: port-io-billing-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Catalog auto discovery API from Port, for catalog auto discovery.
  name: Port Catalog auto discovery API
  slug: port-io-catalog-auto-discovery-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The LLM management API from Port, for llm management.
  name: Port LLM management API
  slug: port-io-llm-management-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The MCP Connectors API from Port, for mcp connectors.
  name: Port MCP Connectors API
  slug: port-io-mcp-connectors-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Plugin API from Port, for plugin.
  name: Port Plugin API
  slug: port-io-plugin-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Workflows API from Port, for workflows.
  name: Port Workflows API
  slug: port-io-workflows-api
artifact_total: 72
collections:
- collection_type: open
  name: Port REST Blueprints API
  slug: open-port-io-blueprints-api
- collection_type: open
  name: Port REST Blueprints Entities API
  slug: open-port-io-entities-api
- collection_type: open
  name: Port REST API
  slug: open-port-io
common:
- group: agent
  href: https://artifacts.apis.io/port-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/port-io/rules/port-io-rules.yml
  title: ''
  type: Spectral
  url: rules/port-io-rules.yml
- group: design
  href: https://artifacts.apis.io/port-io/json-ld/port-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/port-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/port-io/vocabulary/port-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/port-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/port-io/data-model/port-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/port-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.port.io/security
- group: design
  href: https://artifacts.apis.io/port-io/errors/port-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/port-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/port-io/conformance/port-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/port-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/port-io/llms/port-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/port-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/port-io/well-known/port-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/port-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/port-io/hosts/port-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/port-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/port-io/integrations/port-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/port-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/port-io/vendors/port-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/port-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.port.io/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.port.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.port.io/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.port.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.port.io/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.port.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.port.io/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.port.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.port.io/agent-management/port-mcp-server/installation/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.backstage-plugin.getport.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.port.io/api-reference/port-api/
- group: other
  href: https://artifacts.apis.io/port-io/capabilities/port-io-capability-edges.yml
  title: Port Business Capability Map
  type: CapabilityMap
  url: capabilities/port-io-capability-edges.yml
- group: docs
  title: ''
  type: OpenAPISource
  url: https://api.port.io/swagger/json
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/port-labs/ocean/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/port-labs/ocean/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/port-labs/ocean/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/port-labs/ocean/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/port-labs/ocean/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/port-io/agentic-access/port-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/port-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/port-io/security/port-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/port-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/port-io/security/port-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/port-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/port-io/security/port-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/port-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/port-io/authentication/port-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/port-io-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getport
- group: company
  title: ''
  type: Website
  url: https://www.port.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.port.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/port-labs
- group: commercial
  href: https://artifacts.apis.io/port-io/plans/port-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/port-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/port-io/rate-limits/port-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/port-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/port-io/finops/port-io-finops.yml
  title: ''
  type: FinOps
  url: finops/port-io-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.port.io/llms.txt
- group: other
  href: https://artifacts.apis.io/port-io/compliance/port-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/port-io-compliance.yml
coverage:
  checked: '2026-12-11'
  detail: Docs are rendered via Docusaurus JavaScript and no OpenAPI spec was discoverable despite probing common endpoints.
  evidence:
  - status: 404
    url: https://api.port.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Port is an Internal Developer Portal built around an API-first software catalog, customizable blueprints and entities, self-service actions, and scorecards. Platform teams model their own domain (services, environments, pipelines, AI agents, cloud resources) as blueprints, ingest data from integrations (GitHub, GitLab, AWS, Azure, GCP, Kubernetes, Datadog, PagerDuty, Snyk, ServiceNow), and expose developer workflows as self-service actions backed by GitHub Actions, GitLab pipelines, Jenkins, Argo, or webhooks. Everything in Port - blueprints, entities, actions, runs, scorecards, integrations, pages, webhooks, AI agents - is reachable via the public REST API.
finops:
- has_sources: false
  method: generated
  name: Port Finops
  primary_unit: ''
  service_category: API
  slug: port-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/port-io.png
json_schemas:
- name: api.GetLogsResponse
  property_count: 3
  slug: port-io-api-get-logs-response
- name: createAndGetPluginUploadUrlResponse
  property_count: 2
  slug: port-io-create-and-get-plugin-upload-url-response
- name: createWorkflowBodyInput
  property_count: 9
  slug: port-io-create-workflow-body-input
- name: Entities query
  property_count: 2
  slug: port-io-def-1
- name: Search identifier query
  property_count: 2
  slug: port-io-def-5
- name: Search relations query
  property_count: 2
  slug: port-io-def-6
- name: Entities query
  property_count: 2
  slug: port-io-def-7
- name: /schemas/widgets
  property_count: 0
  slug: port-io-def-8
- name: Entities query
  property_count: 2
  slug: port-io-docs-7a3cf54e1033d621-schema0
- name: docs_e12114b533d7eb4d___schema0
  property_count: 0
  slug: port-io-docs-e12114b533d7eb4d-schema0
- name: Entities query
  property_count: 2
  slug: port-io-docs-e12114b533d7eb4d-schema1
- name: finalizePluginUploadBodyInput
  property_count: 4
  slug: port-io-finalize-plugin-upload-body-input
- name: getPluginByIdentifierResponse
  property_count: 2
  slug: port-io-get-plugin-by-identifier-response
- name: listPluginsResponse
  property_count: 2
  slug: port-io-list-plugins-response
- name: updatePluginMetadataBodyInput
  property_count: 3
  slug: port-io-update-plugin-metadata-body-input
- name: updatePluginMetadataResponse
  property_count: 2
  slug: port-io-update-plugin-metadata-response
- name: updateWorkflowBodyInput
  property_count: 9
  slug: port-io-update-workflow-body-input
- name: userInputs
  property_count: 6
  slug: port-io-user-inputs
- name: workflowRunListItem
  property_count: 13
  slug: port-io-workflow-run-list-item
- name: workflowRun
  property_count: 14
  slug: port-io-workflow-run
- name: workflow
  property_count: 15
  slug: port-io-workflow
jsonld:
- class_count: 94
  name: Port Io Context
  property_count: 114
  slug: port-io-context
layout: provider
modified: '2026-05-23'
name: Port
nav: Providers
network: true
overview: 'Port publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Blueprints API, Entities API, Action Runs API, and 34 more. Tagged areas include Internal Developer Portal, Service Catalog, Self-Service Actions, Platform Engineering, and Scorecards.


  The Port catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Port''s developer surface includes support, pricing, engineering blog, getting-started guide, API reference, authentication, documentation, and 38 more developer resources.'
plans:
- name: Port Plans Pricing
  plan_count: 1
  slug: port-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Port Rate Limits
  slug: port-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Port API Rules
  rule_count: 55
  severity_counts:
    error: 36
    hint: 0
    info: 6
    warn: 13
  slug: port-io-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: 1.52
      facet: open_source
      score: 75.1
      weight: 0.1
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 59.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.83
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 62.1
    discoverability: 91.1
    operational_transparency: 52.4
  open_source:
    applies: true
    score: 75.1
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.8
      total: 24
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/port-io/port-io-2026-06-20T191928.png
security:
- kind: authentication
  name: Port Authentication
  slug: port-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Port Domain Security
  slug: port-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Port Vulnerability Disclosure
  slug: port-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Port Trust Center
  slug: port-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: get-apps
  slug: port-io-get-apps
  url: https://artifacts.apis.io/port-io/skills/port-io-get-apps.md
slug: port-io
tags:
- Internal Developer Portal
- Service Catalog
- Self-Service Actions
- Platform Engineering
- Scorecards
- Developer Experience
- Developer Portal
website: https://www.port.io/
---
