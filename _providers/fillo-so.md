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
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 6
  name: Fillo Agentic Access
  operation_count: 65
  slug: fillo-so-agentic-access
  summary_line: 65 operations · 37 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Agents API from Fillo — 2 operation(s) for agents.
  name: Fillo Agents API
  slug: fillo-so-agents-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Credentials API from Fillo — 4 operation(s) for credentials.
  name: Fillo Credentials API
  slug: fillo-so-credentials-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Deliveries API from Fillo — 3 operation(s) for deliveries.
  name: Fillo Deliveries API
  slug: fillo-so-deliveries-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Fillo Management API API from Fillo — 1 operation(s) for fillo management api.
  name: Fillo Fillo Management API
  slug: fillo-so-fillo-management-api-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Forms API from Fillo — 6 operation(s) for forms.
  name: Fillo Forms API
  slug: fillo-so-forms-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Insights API from Fillo — 1 operation(s) for insights.
  name: Fillo Insights API
  slug: fillo-so-insights-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Integrations API from Fillo — 8 operation(s) for integrations.
  name: Fillo Integrations API
  slug: fillo-so-integrations-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Members API from Fillo — 4 operation(s) for members.
  name: Fillo Members API
  slug: fillo-so-members-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Respondents API from Fillo — 3 operation(s) for respondents.
  name: Fillo Respondents API
  slug: fillo-so-respondents-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Responses API from Fillo — 6 operation(s) for responses.
  name: Fillo Responses API
  slug: fillo-so-responses-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Settings API from Fillo — 1 operation(s) for settings.
  name: Fillo Settings API
  slug: fillo-so-settings-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Storage API from Fillo — 2 operation(s) for storage.
  name: Fillo Storage API
  slug: fillo-so-storage-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Webhooks API from Fillo — 2 operation(s) for webhooks.
  name: Fillo Webhooks API
  slug: fillo-so-webhooks-api
- baseURL: https://fillo.so
  baseurl_source: declared
  description: The Workspace API from Fillo — 5 operation(s) for workspace.
  name: Fillo Workspace API
  slug: fillo-so-workspace-api
artifact_total: 50
asyncapis:
- description: ''
  name: Fillo So Webhooks
  slug: fillo-so-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fillo-so/capabilities/fillo-so-capability-edges.yml
  title: Fillo Business Capability Map
  type: CapabilityMap
  url: capabilities/fillo-so-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/fillo-so/integrations/fillo-so-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fillo-so-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/fillo-so/agentic-access/fillo-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fillo-so-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fillo-so/rate-limits/fillo-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fillo-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fillo-so/plans/fillo-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fillo-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/rules/fillo-so-rules.yml
  title: ''
  type: Spectral
  url: rules/fillo-so-rules.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/json-ld/fillo-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fillo-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/fillo-so/vocabulary/fillo-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fillo-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fillo-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/asyncapi/fillo-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fillo-so-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/data-model/fillo-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fillo-so-data-model.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/components/fillo-so-components.yml
  title: ''
  type: Components
  url: components/fillo-so-components.yml
- group: build
  href: https://artifacts.apis.io/fillo-so/cli/fillo-so-cli.yml
  title: ''
  type: CLI
  url: cli/fillo-so-cli.yml
- group: operate
  href: https://artifacts.apis.io/fillo-so/changelog/fillo-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fillo-so-changelog.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/conventions/fillo-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fillo-so-conventions.yml
- group: start
  href: https://artifacts.apis.io/fillo-so/sandbox/fillo-so-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fillo-so-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fillo-so/scopes/fillo-so-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fillo-so-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fillo-so/lifecycle/fillo-so-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fillo-so-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/lifecycle/fillo-so-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fillo-so-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/errors/fillo-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fillo-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fillo-so/conformance/fillo-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fillo-so-conformance.yml
- group: other
  href: https://artifacts.apis.io/fillo-so/overlays/fillo-so-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fillo-so-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fillo-so/llms/fillo-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fillo-so-llms.txt
- group: build
  href: https://artifacts.apis.io/fillo-so/mcp/fillo-so-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fillo-so-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fillo-so/mcp/fillo-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fillo-so-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fillo-so/well-known/fillo-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fillo-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/fillo-so/hosts/fillo-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fillo-so-hosts.yml
- group: build
  href: https://artifacts.apis.io/fillo-so/packages/fillo-so-packages.yml
  title: ''
  type: SDKs
  url: packages/fillo-so-packages.yml
- group: build
  href: https://artifacts.apis.io/fillo-so/packages/fillo-so-packages.yml
  title: ''
  type: Packages
  url: packages/fillo-so-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jacobfunch
- group: auth
  href: https://artifacts.apis.io/fillo-so/authentication/fillo-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fillo-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fillo-so/security/fillo-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fillo-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fillo.so/
- group: docs
  title: ''
  type: Documentation
  url: https://fillo.so/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fillo.so/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://fillo.so/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://fillo.so/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://fillo.so/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fillo.so/signup
- group: start
  title: ''
  type: Login
  url: https://fillo.so/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fillo.so/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fillo.so/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://fillo.so/legal/security
created: '2026-11-07'
description: Fillo is a forms-as-infrastructure product that lets coding agents and developers build structured forms into their own products without hand-building the backend. The service handles validation, file uploads, versioning, response storage, webhooks, and delivery, and exposes a Management API, SDKs, CLI, and embeddable form widgets so flows like support requests, beta access, product feedback, approvals, cancellations, and data export requests can be dropped into any application.
image: https://fillo.so/opengraph-image?48f2a051b4bb8a56
json_schemas:
- name: AgentGrant
  property_count: 8
  slug: fillo-so-agent-grant
- name: ConfirmTarget
  property_count: 1
  slug: fillo-so-confirm-target
- name: CredentialSummary
  property_count: 5
  slug: fillo-so-credential-summary
- name: DeliveryHealth
  property_count: 4
  slug: fillo-so-delivery-health
- name: DriveFolderListing
  property_count: 2
  slug: fillo-so-drive-folder-listing
- name: DriveFolder
  property_count: 2
  slug: fillo-so-drive-folder
- name: FormDetail
  property_count: 9
  slug: fillo-so-form-detail
- name: FormDrafts
  property_count: 4
  slug: fillo-so-form-drafts
- name: FormInsights
  property_count: 20
  slug: fillo-so-form-insights
- name: FormSettingsEnvelope
  property_count: 1
  slug: fillo-so-form-settings-envelope
- name: FormSettings
  property_count: 0
  slug: fillo-so-form-settings
- name: FormStorage
  property_count: 3
  slug: fillo-so-form-storage
- name: FormSummary
  property_count: 6
  slug: fillo-so-form-summary
- name: FormVersion
  property_count: 4
  slug: fillo-so-form-version
- name: IntegrationConnections
  property_count: 3
  slug: fillo-so-integration-connections
- name: Respondent
  property_count: 8
  slug: fillo-so-respondent
- name: ResponseSummary
  property_count: 6
  slug: fillo-so-response-summary
- name: WebhookAuthenticationInput
  property_count: 2
  slug: fillo-so-webhook-authentication-input
- name: WebhookCreated
  property_count: 5
  slug: fillo-so-webhook-created
- name: Webhook
  property_count: 5
  slug: fillo-so-webhook
- name: WorkspaceMembers
  property_count: 2
  slug: fillo-so-workspace-members
jsonld:
- class_count: 24
  name: Fillo So Context
  property_count: 78
  slug: fillo-so-context
layout: provider
mcp_servers:
- description: Fillo's hosted Model Context Protocol server lets a coding agent sign in with OAuth 2.1 (S256 PKCE + Dynamic Client Registration), choose a workspace/project, and build, publish, and operate forms aga
  name: Fillo MCP server
  slug: fillo-mcp-server
modified: '2026-11-07'
name: Fillo
nav: Providers
network: true
overview: 'Fillo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agents API, Credentials API, Deliveries API, and 11 more. Tagged areas include Forms, Form Builder, Developer Tools, Embeddable Widgets, and Webhook.


  The Fillo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fillo''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 36 more developer resources.'
plans:
- name: Fillo Plans Pricing
  plan_count: 7
  slug: fillo-so-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Fillo Rate Limits
  slug: fillo-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Fillo API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 12
  slug: fillo-so-rules
scopes:
- name: Fillo Scopes
  scope_count: 17
  slug: fillo-so-scopes
  summary_line: 17 scopes
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.63
  coverage:
    artifact_dirs: 34
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 79.8
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 71.4
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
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
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fillo Authentication
  slug: fillo-so-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Fillo Domain Security
  slug: fillo-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: build-and-publish-form
  slug: fillo-so-build-and-publish-form
  url: https://artifacts.apis.io/fillo-so/skills/fillo-so-build-and-publish-form.md
- name: collect-and-export-responses
  slug: fillo-so-collect-and-export-responses
  url: https://artifacts.apis.io/fillo-so/skills/fillo-so-collect-and-export-responses.md
- name: configure-webhooks
  slug: fillo-so-configure-webhooks
  url: https://artifacts.apis.io/fillo-so/skills/fillo-so-configure-webhooks.md
- name: manage-integrations
  slug: fillo-so-manage-integrations
  url: https://artifacts.apis.io/fillo-so/skills/fillo-so-manage-integrations.md
- name: operate-workspace
  slug: fillo-so-operate-workspace
  url: https://artifacts.apis.io/fillo-so/skills/fillo-so-operate-workspace.md
slug: fillo-so
tags:
- Forms
- Form Builder
- Developer Tools
- Embeddable Widgets
- Webhook
- Validation
- File Uploads
- SDK
- CLI
- Management API
website: https://fillo.so/
---
