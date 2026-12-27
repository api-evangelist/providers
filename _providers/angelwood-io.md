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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Angelwood Agentic Access
  operation_count: 8
  slug: angelwood-io-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: Read-only remote MCP server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT or Cursor look up clients, projects, open tasks and invoices after OAuth sign-in with an Angelwood account
  name: Angelwood MCP Server
  slug: angelwood-mcp-server
- baseURL: https://api.angelwood.io/api/v1
  baseurl_source: declared
  description: The Clients API from Angelwood, for clients.
  name: Angelwood Clients API
  slug: angelwood-io-clients-api
- baseURL: https://api.angelwood.io/api/v1
  baseurl_source: declared
  description: The Invoices API from Angelwood, for invoices.
  name: Angelwood Invoices API
  slug: angelwood-io-invoices-api
- baseURL: https://api.angelwood.io/api/v1
  baseurl_source: declared
  description: The Me API from Angelwood, for me.
  name: Angelwood Me API
  slug: angelwood-io-me-api
- baseURL: https://api.angelwood.io/api/v1
  baseurl_source: declared
  description: The Projects API from Angelwood, for projects.
  name: Angelwood Projects API
  slug: angelwood-io-projects-api
- baseURL: https://api.angelwood.io/api/v1
  baseurl_source: declared
  description: The Tasks API from Angelwood, for tasks.
  name: Angelwood Tasks API
  slug: angelwood-io-tasks-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/angelwood-io/agentic-access/angelwood-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/angelwood-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/angelwood-io/rate-limits/angelwood-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angelwood-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/angelwood-io/plans/angelwood-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angelwood-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/rules/angelwood-io-rules.yml
  title: ''
  type: Spectral
  url: rules/angelwood-io-rules.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/json-ld/angelwood-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/angelwood-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/angelwood-io/vocabulary/angelwood-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/angelwood-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/angelwood-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/data-model/angelwood-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/angelwood-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/angelwood-io/cli/angelwood-io-cli.yml
  title: ''
  type: CLI
  url: cli/angelwood-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/angelwood-io/changelog/angelwood-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/angelwood-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/conventions/angelwood-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/angelwood-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/angelwood-io/scopes/angelwood-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/angelwood-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/lifecycle/angelwood-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/angelwood-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/errors/angelwood-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/angelwood-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/angelwood-io/conformance/angelwood-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/angelwood-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/angelwood-io/llms/angelwood-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelwood-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/angelwood-io/llms/angelwood-io-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelwood-io-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/angelwood-io/mcp/angelwood-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/angelwood-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/angelwood-io/well-known/angelwood-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angelwood-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/angelwood-io/hosts/angelwood-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/angelwood-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/angelwood-io/integrations/angelwood-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/angelwood-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/angelwood-io/vendors/angelwood-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/angelwood-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/angelwood-io/packages/angelwood-io-packages.yml
  title: ''
  type: SDKs
  url: packages/angelwood-io-packages.yml
- group: build
  href: https://artifacts.apis.io/angelwood-io/packages/angelwood-io-packages.yml
  title: ''
  type: Packages
  url: packages/angelwood-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/angelwood-io/authentication/angelwood-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/angelwood-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/angelwood-io/security/angelwood-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angelwood-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://angelwood.io/
- group: docs
  title: ''
  type: Documentation
  url: https://angelwood.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://angelwood.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://angelwood.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://angelwood.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://angelwood.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://app.angelwood.io/sign-up
- group: start
  title: ''
  type: SignUp
  url: https://app.angelwood.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.angelwood.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://angelwood.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://angelwood.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://angelwood.io/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://angelwood.io/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://angelwood.io/status
- group: operate
  title: ''
  type: Support
  url: https://angelwood.io/contact
- group: build
  title: ''
  type: Integrations
  url: https://angelwood.io/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NewOdysseyConsulting
- group: other
  title: ''
  type: Subprocessors
  url: https://angelwood.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://angelwood.io/privacy
created: '2026-12-24'
description: Angelwood is client portal and client operations software for agencies, consultants and professional services firms, operated by New Odyssey Ltd (UK). It combines reviewed client updates, recorded client approvals, onboarding plans and document requests with proposals, time tracking and invoicing. Developers reach Angelwood data through a REST API (API key) for reading clients, projects, tasks and invoices and creating clients and tasks, a read-only remote MCP server with OAuth sign-in, and a Node.js command-line client.
image: https://angelwood.io/images/home-page.webp
json_schemas:
- name: Client
  property_count: 7
  slug: angelwood-io-client
- name: Invoice
  property_count: 14
  slug: angelwood-io-invoice
- name: Me
  property_count: 4
  slug: angelwood-io-me
- name: Project
  property_count: 10
  slug: angelwood-io-project
- name: TaskInput
  property_count: 5
  slug: angelwood-io-task-input
- name: Task
  property_count: 11
  slug: angelwood-io-task
jsonld:
- class_count: 8
  name: Angelwood Io Context
  property_count: 31
  slug: angelwood-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.angelwood.io over streamable HTTP requiring OAuth; 6 tools listed.
  name: Angelwood MCP server
  slug: io-angelwood-angelwood
modified: '2026-12-24'
name: Angelwood
nav: Providers
network: true
overview: 'Angelwood publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Clients API, Invoices API, Me API, and 3 more. Tagged areas include Company, Client Portals, Professional Services, Project Management, and Invoicing.


  The Angelwood catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Angelwood''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, getting-started guide, and 38 more developer resources.'
plans:
- name: Angelwood Plans Pricing
  plan_count: 3
  slug: angelwood-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Angelwood Rate Limits
  slug: angelwood-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Angelwood API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 4
  slug: angelwood-io-rules
scopes:
- name: Angelwood Scopes
  scope_count: 2
  slug: angelwood-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Angelwood Authentication
  slug: angelwood-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Angelwood Domain Security
  slug: angelwood-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: angelwood
  slug: angelwood-io-angelwood-skill
  url: https://artifacts.apis.io/angelwood-io/skills/angelwood-io-angelwood-skill.md
- name: angelwood-client-lookup
  slug: angelwood-io-client-lookup
  url: https://artifacts.apis.io/angelwood-io/skills/angelwood-io-client-lookup.md
- name: angelwood-overdue-invoices
  slug: angelwood-io-overdue-invoices
  url: https://artifacts.apis.io/angelwood-io/skills/angelwood-io-overdue-invoices.md
- name: angelwood-task-intake
  slug: angelwood-io-task-intake
  url: https://artifacts.apis.io/angelwood-io/skills/angelwood-io-task-intake.md
slug: angelwood-io
tags:
- Company
- Client Portals
- Professional Services
- Project Management
- Invoicing
- Time Tracking
- MCP
- Agencies
website: https://angelwood.io/
---
