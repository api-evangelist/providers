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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Double Agentic Access
  operation_count: 103
  slug: doublehq-com-agentic-access
  summary_line: 103 operations · 41 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The Activity Log API from Double, for activity log.
  name: Double Activity Log API
  slug: doublehq-com-activity-log-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The branches API from Double, for branches.
  name: Double Branches API
  slug: doublehq-com-branches-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The clients API from Double, for clients.
  name: Double Clients API
  slug: doublehq-com-clients-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The comments API from Double, for comments.
  name: Double Comments API
  slug: doublehq-com-comments-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The contacts API from Double, for contacts.
  name: Double Contacts API
  slug: doublehq-com-contacts-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The digital-notes API from Double, for digital-notes.
  name: Double Digital Notes API
  slug: doublehq-com-digital-notes-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The emails API from Double, for emails.
  name: Double Emails API
  slug: doublehq-com-emails-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The end-closes API from Double, for end-closes.
  name: Double End Closes API
  slug: doublehq-com-end-closes-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The files API from Double, for files.
  name: Double Files API
  slug: doublehq-com-files-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The hook-subscriptions API from Double, for hook-subscriptions.
  name: Double Hook Subscriptions API
  slug: doublehq-com-hook-subscriptions-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The metrics API from Double, for metrics.
  name: Double Metrics API
  slug: doublehq-com-metrics-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The organizers API from Double, for organizers.
  name: Double Organizers API
  slug: doublehq-com-organizers-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The posts API from Double, for posts.
  name: Double Posts API
  slug: doublehq-com-posts-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The projects API from Double, for projects.
  name: Double Projects API
  slug: doublehq-com-projects-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The properties API from Double, for properties.
  name: Double Properties API
  slug: doublehq-com-properties-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The reports API from Double, for reports.
  name: Double Reports API
  slug: doublehq-com-reports-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The sections API from Double, for sections.
  name: Double Sections API
  slug: doublehq-com-sections-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The task-templates API from Double, for task-templates.
  name: Double Task Templates API
  slug: doublehq-com-task-templates-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The tasks API from Double, for tasks.
  name: Double Tasks API
  slug: doublehq-com-tasks-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The Timers API from Double, for timers.
  name: Double Timers API
  slug: doublehq-com-timers-api
- baseURL: https://api.doublehq.com
  baseurl_source: declared
  description: The users API from Double, for users.
  name: Double Users API
  slug: doublehq-com-users-api
artifact_total: 40
common:
- group: agent
  href: https://artifacts.apis.io/doublehq-com/agentic-access/doublehq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doublehq-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/doublehq-com/rate-limits/doublehq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doublehq-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doublehq-com/plans/doublehq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doublehq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/rules/doublehq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/doublehq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/json-ld/doublehq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doublehq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/doublehq-com/vocabulary/doublehq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doublehq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doublehq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/data-model/doublehq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doublehq-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/doublehq-com/changelog/doublehq-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doublehq-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/conventions/doublehq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doublehq-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://doublehq.com/security-statement/
- group: operate
  href: https://artifacts.apis.io/doublehq-com/lifecycle/doublehq-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/doublehq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/lifecycle/doublehq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doublehq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/errors/doublehq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doublehq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doublehq-com/conformance/doublehq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doublehq-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/doublehq-com/overlays/doublehq-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/doublehq-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/doublehq-com/llms/doublehq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doublehq-com-llms.txt
- group: build
  href: https://artifacts.apis.io/doublehq-com/mcp/doublehq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/doublehq-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/doublehq-com/mcp/doublehq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doublehq-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/doublehq-com/well-known/doublehq-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doublehq-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/doublehq-com/well-known/doublehq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doublehq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/doublehq-com/hosts/doublehq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doublehq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/doublehq-com/integrations/doublehq-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/doublehq-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doublehq-com/vendors/doublehq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doublehq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/doublehq-com/scopes/doublehq-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/doublehq-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/doublehq-com/authentication/doublehq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doublehq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doublehq-com/security/doublehq-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/doublehq-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/doublehq-com/security/doublehq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doublehq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doublehq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.doublehq.com/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://help.doublehq.com/en/articles/12713717-double-api-key
- group: start
  title: ''
  type: GettingStarted
  url: https://help.doublehq.com/en/articles/6623897-getting-started-guide
- group: operate
  title: ''
  type: Support
  url: https://help.doublehq.com/en/
- group: company
  title: ''
  type: Blog
  url: https://doublehq.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://doublehq.com/pricing-plans/
- group: start
  title: ''
  type: Login
  url: https://doublehq.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doublehq.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doublehq.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.doublehq.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://doublehq.canny.io/changelog
- group: other
  title: ''
  type: FeatureRequests
  url: https://doublehq.canny.io/feature-requests
- group: company
  title: ''
  type: AboutUs
  url: https://doublehq.com/about-us/
- group: build
  title: ''
  type: Integrations
  url: https://doublehq.com/integrations/
- group: company
  title: ''
  type: Partners
  url: https://partners.doublehq.com/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://help.doublehq.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/doublehq/
created: '2026-12-15'
description: Double (doublehq.com, previously branded Keeper at keeper.app) is AI-powered, ledger-integrated close management software for accounting firms and internal finance teams. It syncs with QuickBooks and Xero to automate month-end close work, client onboarding, task management, receipts and a client portal. Practices can generate an API key (client ID and secret) to integrate other products through the Double API documented in Swagger, and an MCP server lets AI agents manage clients, teammates and tasks. Backed by Y Combinator.
image: https://doublehq.com/wp-content/uploads/2025/12/Double-Website-Preview-e1765463018713.png
json_schemas:
- name: CreateClientPortalPostRequest
  property_count: 6
  slug: doublehq-com-create-client-portal-post-request
- name: FileListItem
  property_count: 10
  slug: doublehq-com-file-list-item
- name: MetricsVariableSummary
  property_count: 11
  slug: doublehq-com-metrics-variable-summary
- name: MetricsVisualSummary
  property_count: 12
  slug: doublehq-com-metrics-visual-summary
- name: OrganizerSlide
  property_count: 12
  slug: doublehq-com-organizer-slide
- name: PropertyColumn
  property_count: 7
  slug: doublehq-com-property-column
jsonld:
- class_count: 57
  name: Doublehq Com Context
  property_count: 169
  slug: doublehq-com-context
layout: provider
mcp_servers:
- description: Double's official hosted remote MCP server gives AI agents tools to read and update a Double account (clients, teammates, tasks and more). Documented for Claude (custom connector), ChatGPT (Double app
  name: Double MCP Server
  slug: double-mcp-server
modified: '2026-12-15'
name: Double
nav: Providers
network: true
overview: 'Double publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Activity Log API, Branches API, Clients API, and 18 more. Tagged areas include Company, Accounting, Bookkeeping, Month-End Close, and Practice Management.


  The Double catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Double''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: Double Plans Pricing
  plan_count: 8
  slug: doublehq-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Double Rate Limits
  slug: doublehq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Double API Rules
  rule_count: 48
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 10
  slug: doublehq-com-rules
scopes:
- name: Double Scopes
  scope_count: 2
  slug: doublehq-com-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 15.1
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.05
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.3
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Double Authentication
  slug: doublehq-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Double Domain Security
  slug: doublehq-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Double Trust Center
  slug: doublehq-com-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 3
skills:
- name: doublehq-onboard-client
  slug: doublehq-com-onboard-client
  url: https://artifacts.apis.io/doublehq-com/skills/doublehq-com-onboard-client.md
- name: doublehq-pull-financial-reports
  slug: doublehq-com-pull-financial-reports
  url: https://artifacts.apis.io/doublehq-com/skills/doublehq-com-pull-financial-reports.md
- name: doublehq-reassign-tasks
  slug: doublehq-com-reassign-tasks
  url: https://artifacts.apis.io/doublehq-com/skills/doublehq-com-reassign-tasks.md
slug: doublehq-com
tags:
- Company
- Accounting
- Bookkeeping
- Month-End Close
- Practice Management
- Fintech
- MCP
website: https://doublehq.com/
---
