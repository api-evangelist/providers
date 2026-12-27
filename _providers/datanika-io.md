---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Datanika Agentic Access
  operation_count: 43
  slug: datanika-io-agentic-access
  summary_line: 43 operations · 25 acting
api_count: 2
apis:
- description: Model Context Protocol server exposing the Datanika REST API as typed tools, read-only by default. Hosted remote endpoint at https://app.datanika.io/mcp authorized with OAuth 2.1 (dynamic client regis
  name: Datanika MCP Server
  slug: datanika-mcp-server
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Catalog API from Datanika, for catalog.
  name: Datanika Catalog API
  slug: datanika-io-catalog-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Connections API from Datanika, for connections.
  name: Datanika Connections API
  slug: datanika-io-connections-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Import API from Datanika, for import.
  name: Datanika Import API
  slug: datanika-io-import-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Notifications API from Datanika, for notifications.
  name: Datanika Notifications API
  slug: datanika-io-notifications-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Pipelines API from Datanika, for pipelines.
  name: Datanika Pipelines API
  slug: datanika-io-pipelines-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Runs API from Datanika, for runs.
  name: Datanika Runs API
  slug: datanika-io-runs-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Schedules API from Datanika, for schedules.
  name: Datanika Schedules API
  slug: datanika-io-schedules-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Transformations API from Datanika, for transformations.
  name: Datanika Transformations API
  slug: datanika-io-transformations-api
- baseURL: https://app.datanika.io/api/v1
  baseurl_source: declared
  description: The Uploads API from Datanika, for uploads.
  name: Datanika Uploads API
  slug: datanika-io-uploads-api
artifact_total: 31
asyncapis:
- description: ''
  name: Datanika Io Webhooks
  slug: datanika-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/datanika-io/agentic-access/datanika-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datanika-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/datanika-io/rate-limits/datanika-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datanika-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datanika-io/plans/datanika-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datanika-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/rules/datanika-io-rules.yml
  title: ''
  type: Spectral
  url: rules/datanika-io-rules.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/json-ld/datanika-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datanika-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/datanika-io/vocabulary/datanika-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datanika-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datanika-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/data-model/datanika-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datanika-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/datanika-io/changelog/datanika-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datanika-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/conventions/datanika-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/datanika-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/conventions/datanika-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datanika-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://datanika.io/trust/
- group: auth
  href: https://artifacts.apis.io/datanika-io/security/datanika-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/datanika-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datanika-io/security/datanika-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datanika-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datanika-io/scopes/datanika-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/datanika-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://datanika.io/api/versioning/
- group: design
  href: https://artifacts.apis.io/datanika-io/lifecycle/datanika-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datanika-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/errors/datanika-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datanika-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datanika-io/conformance/datanika-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datanika-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/datanika-io/overlays/datanika-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datanika-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/datanika-io/llms/datanika-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datanika-io-llms.txt
- group: build
  href: https://artifacts.apis.io/datanika-io/mcp/datanika-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/datanika-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/datanika-io/mcp/datanika-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datanika-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datanika-io/well-known/datanika-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datanika-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/datanika-io/hosts/datanika-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datanika-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/datanika-io/integrations/datanika-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/datanika-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/datanika-io/vendors/datanika-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/datanika-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/datanika-io/packages/datanika-io-packages.yml
  title: ''
  type: SDKs
  url: packages/datanika-io-packages.yml
- group: build
  href: https://artifacts.apis.io/datanika-io/packages/datanika-io-packages.yml
  title: ''
  type: Packages
  url: packages/datanika-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/datanika-io/authentication/datanika-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datanika-io-authentication.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://datanika.io/trust/
- group: other
  title: ''
  type: DataResidency
  url: https://datanika.io/trust/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://datanika.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://datanika.io/dpa/
- group: other
  title: ''
  type: ExitAssistance
  url: https://datanika.io/dpa/
- group: design
  href: https://artifacts.apis.io/datanika-io/asyncapi/datanika-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/datanika-io-webhooks.yml
- group: company
  title: ''
  type: Website
  url: https://datanika.io/
- group: docs
  title: ''
  type: Documentation
  url: https://datanika.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://datanika.io/api/reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://datanika.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://datanika.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://datanika.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datanika-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/datanika-io/datanika-core
- group: commercial
  title: ''
  type: Pricing
  url: https://datanika.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.datanika.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.datanika.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datanika.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datanika.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://datanika.io/contact
- group: docs
  title: Self-Hosting Guide
  type: Documentation
  url: https://datanika.io/docs/self-hosting/
- group: docs
  title: AI Agents Guide
  type: Documentation
  url: https://datanika.io/docs/ai-agents/
- group: docs
  title: Agent Guide (markdown)
  type: Documentation
  url: https://app.datanika.io/api/v1/agent-guide.md
- group: auth
  href: https://artifacts.apis.io/datanika-io/security/datanika-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datanika-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datanika-io/security/datanika-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datanika-io-domain-security.yml
created: '2026-12-24'
description: Datanika is an open-source (AGPL-3.0) data pipeline platform that combines extract-and-load with dlt, SQL transformations with dbt-core, cron scheduling with dependencies, run monitoring and an auto-generated data catalog in a single multi-tenant product, offered as a hosted service at app.datanika.io and as a self-hosted Docker Compose deployment. Its REST API under /api/v1 scripts the same operations as the UI (connections, uploads, pipelines, transformations, schedules, runs, notification channels, bulk import and the catalog) with scoped bearer API keys, Idempotency-Key replay protection, compile and preview endpoints that let an AI agent validate dbt SQL before running it, and a hosted OAuth 2.1 MCP server plus a local stdio MCP package (datanika-mcp on PyPI). The operator of record named in its Data Processing Addendum is Individual Entrepreneur Evgenii Timofeev (Tbilisi, Georgia); hosting and data are in Greece (EU).
image: https://datanika.io/logo.png
json_schemas:
- name: Create connection request
  property_count: 0
  slug: datanika-io-connection-create
- name: Connection
  property_count: 6
  slug: datanika-io-connection
- name: ImportRequest
  property_count: 9
  slug: datanika-io-import-request
- name: RunCancellation
  property_count: 12
  slug: datanika-io-run-cancellation
- name: Run
  property_count: 11
  slug: datanika-io-run
- name: Create upload request
  property_count: 5
  slug: datanika-io-upload-create
jsonld:
- class_count: 107
  name: Datanika Io Context
  property_count: 148
  slug: datanika-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.datanika.io requiring OAuth; 25 tools listed.
  name: Datanika MCP Server
  slug: datanika-mcp-server
modified: '2026-12-24'
name: Datanika
nav: Providers
network: true
overview: 'Datanika publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Catalog API, Connections API, Import API, and 7 more. Tagged areas include Company, Data Pipeline, ELT, dbt, and Data Integration.


  The Datanika catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Datanika''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 48 more developer resources.'
plans:
- name: Datanika Plans Pricing
  plan_count: 3
  slug: datanika-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Datanika Rate Limits
  slug: datanika-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Datanika API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 3
  slug: datanika-io-rules
scopes:
- name: Datanika Scopes
  scope_count: 15
  slug: datanika-io-scopes
  summary_line: 15 scopes
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.07
      facet: regulatory
      mean: 15.1
      score: 62.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.17
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 62.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Datanika Authentication
  slug: datanika-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Datanika Domain Security
  slug: datanika-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Datanika Vulnerability Disclosure
  slug: datanika-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Datanika Trust Center
  slug: datanika-io-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: datanika-build-and-run-transformation
  slug: datanika-io-build-and-run-transformation
  url: https://artifacts.apis.io/datanika-io/skills/datanika-io-build-and-run-transformation.md
- name: datanika-bulk-import-configuration
  slug: datanika-io-bulk-import-configuration
  url: https://artifacts.apis.io/datanika-io/skills/datanika-io-bulk-import-configuration.md
- name: datanika-debug-failed-run
  slug: datanika-io-debug-failed-run
  url: https://artifacts.apis.io/datanika-io/skills/datanika-io-debug-failed-run.md
slug: datanika-io
tags:
- Company
- Data Pipeline
- ELT
- dbt
- Data Integration
- Open Source
- MCP
- AI Agents
website: https://datanika.io/
---
