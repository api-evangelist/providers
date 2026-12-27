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
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Taskade Agentic Access
  operation_count: 64
  slug: taskade-com-agentic-access
  summary_line: 64 operations · 35 acting
api_count: 3
apis:
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Agent resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Agent API
  slug: taskade-com-agent-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Bundle resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Bundle API
  slug: taskade-com-bundle-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Folder resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Folder API
  slug: taskade-com-folder-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Me resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Me API
  slug: taskade-com-me-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Media resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Media API
  slug: taskade-com-media-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Project resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Project API
  slug: taskade-com-project-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Task resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Task API
  slug: taskade-com-task-api
- baseURL: https://www.taskade.com/api/v1
  baseurl_source: declared
  description: The Workspace resources of the Taskade REST API v1, authenticated with a personal access token or OAuth 2.0.
  name: Taskade Workspace API
  slug: taskade-com-workspace-api
- baseURL: https://www.taskade.com/api/v2
  baseurl_source: declared
  description: 'RPC-style Taskade Action API (v2, Beta): POST operations such as listSpaces and promptAgent returning an ok-discriminated envelope, adding agent capabilities and task writes beside REST v1. Authentica'
  name: Taskade Action API (v2, Beta)
  slug: taskade-com-action-api
artifact_total: 33
asyncapis:
- description: ''
  name: Taskade Com Webhooks
  slug: taskade-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/taskade-com/rate-limits/taskade-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taskade-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/taskade-com/mcp/taskade-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taskade-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/taskade-com/integrations/taskade-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/taskade-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taskade-com/capabilities/taskade-com-capability-edges.yml
  title: Taskade Business Capability Map
  type: CapabilityMap
  url: capabilities/taskade-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taskade-com/agentic-access/taskade-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskade-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/taskade-com/plans/taskade-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskade-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/rules/taskade-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taskade-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/json-ld/taskade-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskade-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskade-com/vocabulary/taskade-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskade-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taskade-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/asyncapi/taskade-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taskade-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/data-model/taskade-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskade-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/taskade-com/cli/taskade-com-cli.yml
  title: ''
  type: CLI
  url: cli/taskade-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/taskade-com/changelog/taskade-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taskade-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/conventions/taskade-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taskade-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.taskade.com/security
- group: auth
  href: https://artifacts.apis.io/taskade-com/authentication/taskade-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskade-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/errors/taskade-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taskade-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taskade-com/conformance/taskade-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskade-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taskade-com/llms/taskade-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskade-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/taskade-com/well-known/taskade-com-taskade-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taskade-com-taskade-security.txt
- group: auth
  href: https://artifacts.apis.io/taskade-com/well-known/taskade-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taskade-com-security.txt
- group: auth
  href: https://artifacts.apis.io/taskade-com/well-known/taskade-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taskade-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/taskade-com/well-known/taskade-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskade-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskade-com/hosts/taskade-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskade-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskade-com/vendors/taskade-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskade-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/taskade-com/packages/taskade-com-packages.yml
  title: ''
  type: SDKs
  url: packages/taskade-com-packages.yml
- group: build
  href: https://artifacts.apis.io/taskade-com/packages/taskade-com-packages.yml
  title: ''
  type: Packages
  url: packages/taskade-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.taskade.com/learn/automation/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taskade.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.taskade.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.taskade.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.taskade.com/templates/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taskade.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taskade.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.taskade.com/press
- group: start
  title: ''
  type: Login
  url: https://www.taskade.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taskade
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.taskade.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.taskade.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.taskade.com/docs/getting-started/developer-platform
- group: docs
  title: ''
  type: Documentation
  url: https://developers.taskade.com/
- group: auth
  href: https://artifacts.apis.io/taskade-com/security/taskade-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taskade-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taskade-com/security/taskade-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taskade-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taskade-com/security/taskade-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskade-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taskade.com
- group: other
  title: ''
  type: APICatalog
  url: https://www.taskade.com/.well-known/api-catalog
- group: docs
  title: ''
  type: APIReference
  url: https://www.taskade.com/docs/rest
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://www.taskade.com/docs/mcp
created: '2026-11-25'
description: Taskade is an AI workspace for projects, tasks, AI agents and automations, and an AI app builder (Taskade Genesis) that turns plain language into hosted apps. Developers reach it through the REST API v1 (OpenAPI 3.0.3), the beta Action API v2, and a hosted MCP server at https://www.taskade.com/mcp with a local stdio package; the REST API takes a personal access token or OAuth 2.0.
image: https://www.taskade.com/static_images/taskade-genesis-mascot-2026.png
json_schemas:
- name: BundleInstallation
  property_count: 7
  slug: taskade-com-bundle-installation
- name: Convo
  property_count: 5
  slug: taskade-com-convo
- name: Date
  property_count: 3
  slug: taskade-com-date
- name: Field
  property_count: 2
  slug: taskade-com-field
- name: Media
  property_count: 3
  slug: taskade-com-media
- name: Project
  property_count: 2
  slug: taskade-com-project
- name: ProjectTemplate
  property_count: 2
  slug: taskade-com-project-template
- name: SpaceAgent
  property_count: 4
  slug: taskade-com-space-agent
jsonld:
- class_count: 15
  name: Taskade Com Context
  property_count: 32
  slug: taskade-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.taskade.com requiring OAuth.
  name: Taskade MCP Server
  slug: taskade-com-mcp-yml
modified: '2026-12-19'
name: Taskade
nav: Providers
network: true
overview: 'Taskade publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, Bundle API, Folder API, and 6 more. Tagged areas include Collaboration, Artificial Intelligence, Productivity, Remote Work, and Low-Code.


  The Taskade catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Taskade''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 42 more developer resources.'
plans:
- name: Taskade Plans Pricing
  plan_count: 5
  slug: taskade-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Taskade Rate Limits
  slug: taskade-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Taskade API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: taskade-com-rules
scopes:
- name: Taskade Scopes
  scope_count: 0
  slug: taskade-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.5
  coverage:
    artifact_dirs: 31
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 67.9
    developer_ergonomics: 69.1
    discoverability: 98.3
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 90.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Taskade Authentication
  slug: taskade-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Taskade Domain Security
  slug: taskade-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taskade Vulnerability Disclosure
  slug: taskade-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Taskade Trust Center
  slug: taskade-com-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: taskade-com-bundle-migration
  slug: taskade-com-bundle-migration
  url: https://artifacts.apis.io/taskade-com/skills/taskade-com-bundle-migration.md
- name: taskade-com-create-and-complete-task
  slug: taskade-com-create-and-complete-task
  url: https://artifacts.apis.io/taskade-com/skills/taskade-com-create-and-complete-task.md
- name: taskade-com-create-and-generate-agent
  slug: taskade-com-create-and-generate-agent
  url: https://artifacts.apis.io/taskade-com/skills/taskade-com-create-and-generate-agent.md
- name: taskade-com-create-project-in-workspace
  slug: taskade-com-create-project-in-workspace
  url: https://artifacts.apis.io/taskade-com/skills/taskade-com-create-project-in-workspace.md
slug: taskade-com
tags:
- Collaboration
- Artificial Intelligence
- Productivity
- Remote Work
- Low-Code
website: https://www.taskade.com
---
