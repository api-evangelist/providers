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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 73.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Officely Agentic Access
  operation_count: 9
  slug: officely-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: The Officely domain API for bookings, availability, holds, waitlists, approvals, places, resources, people, groups, roles, automations, signals, events and webhook endpoints. Requests authenticate wit
  name: Officely HTTP API
  slug: officely-http-api
- description: 'Remote MCP server over streamable HTTP that lets an agent search API methods, read the docs, and run read and write code against an Officely account. People sign in with OAuth; unattended agents send '
  name: Officely MCP Server
  slug: officely-mcp-server
- baseURL: https://api.getofficely.com
  baseurl_source: declared
  description: People and team lookup data.
  name: Officely Directory API
  slug: officely-directory-api
- baseURL: https://api.getofficely.com
  baseurl_source: declared
  description: Calculated office and people reports.
  name: Officely Insights API
  slug: officely-insights-api
- baseURL: https://api.getofficely.com
  baseurl_source: declared
  description: Offices in the workspace.
  name: Officely Offices API
  slug: officely-offices-api
- baseURL: https://api.getofficely.com
  baseurl_source: declared
  description: Detailed status rows and bookings exports.
  name: Officely Work statuses API
  slug: officely-work-statuses-api
artifact_total: 25
asyncapis:
- description: ''
  name: Officely Webhooks
  slug: officely-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/officely/agentic-access/officely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/officely-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/officely/rate-limits/officely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/officely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/officely/plans/officely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/officely-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/officely/rules/officely-rules.yml
  title: ''
  type: Spectral
  url: rules/officely-rules.yml
- group: design
  href: https://artifacts.apis.io/officely/json-ld/officely-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/officely-context.jsonld
- group: design
  href: https://artifacts.apis.io/officely/vocabulary/officely-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/officely-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/officely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/officely/asyncapi/officely-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/officely-webhooks.yml
- group: design
  href: https://artifacts.apis.io/officely/data-model/officely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/officely-data-model.yml
- group: design
  href: https://artifacts.apis.io/officely/conventions/officely-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/officely-conventions.yml
- group: design
  href: https://artifacts.apis.io/officely/conventions/officely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/officely-conventions.yml
- group: auth
  href: https://artifacts.apis.io/officely/security/officely-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/officely-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/officely/scopes/officely-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/officely-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.officely.app/reference/versioning
- group: design
  href: https://artifacts.apis.io/officely/lifecycle/officely-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/officely-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/officely/errors/officely-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/officely-error-codes.yml
- group: design
  href: https://artifacts.apis.io/officely/errors/officely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/officely-problem-types.yml
- group: design
  href: https://artifacts.apis.io/officely/conformance/officely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/officely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/officely/llms/officely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/officely-llms.txt
- group: build
  href: https://artifacts.apis.io/officely/mcp/officely-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/officely-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/officely/mcp/officely-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/officely-mcp.yml
- group: agent
  href: https://artifacts.apis.io/officely/well-known/officely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/officely-well-known.yml
- group: other
  href: https://artifacts.apis.io/officely/hosts/officely-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/officely-hosts.yml
- group: build
  href: https://artifacts.apis.io/officely/integrations/officely-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/officely-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/officely/vendors/officely-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/officely-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://getofficely.com/status
- group: auth
  href: https://artifacts.apis.io/officely/authentication/officely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/officely-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://getofficely.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getofficely.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.officely.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.officely.app/reference/http-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.officely.app/building/first-request
- group: operate
  title: ''
  type: Support
  url: https://docs.officely.app/building/support
- group: company
  title: ''
  type: Blog
  url: https://getofficely.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/officely
- group: commercial
  title: ''
  type: Pricing
  url: https://getofficely.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getofficely.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getofficely.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/officely/security/officely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/officely-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.officely.app/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://trust.officely.app/data-handling
- group: operate
  title: ''
  type: IncidentNotification
  url: https://trust.officely.app/data-processing-agreement
- group: other
  title: ''
  type: ExitAssistance
  url: https://trust.officely.app/data-processing-agreement
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getofficely.com/privacy-policy
created: '2026-12-23'
description: Officely (YC S17; legal entity Hotelflex Limited, trading as Officely) is workplace management software for booking desks, meeting rooms and car parking in Microsoft Teams and the web, with booking rules and approvals, interactive floor plans, visitor management and attendance reports. For developers it publishes an HTTP API at api.officely.app (Account API Tokens, dated Officely-Version header, idempotency keys, Standard Webhooks events), a read-only reporting API at api.getofficely.com with a published OpenAPI definition, and a remote MCP server at mcp.officely.app with OAuth sign-in, plus Claude Code and Codex plugins.
image: https://officely.app/officely-icon.png
json_schemas:
- name: ListOfficesResponse
  property_count: 1
  slug: officely-list-offices-response
- name: ListWorkStatusesResponse
  property_count: 2
  slug: officely-list-work-statuses-response
- name: PeopleInsightsResponse
  property_count: 2
  slug: officely-people-insights-response
- name: TeamsResponse
  property_count: 2
  slug: officely-teams-response
- name: UsersResponse
  property_count: 2
  slug: officely-users-response
- name: WorkStatusesResponse
  property_count: 2
  slug: officely-work-statuses-response
jsonld:
- class_count: 39
  name: Officely Context
  property_count: 81
  slug: officely-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.officely.app requiring OAuth; 4 tools listed.
  name: Officely MCP Server
  slug: officely-mcp-server
modified: '2026-12-23'
name: Officely
nav: Providers
network: true
overview: 'Officely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Directory API, Insights API, Offices API, and 3 more. Tagged areas include Company, Workplace Management, Desk Booking, Room Booking, and Hybrid Work.


  The Officely catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Officely''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Officely Plans Pricing
  plan_count: 2
  slug: officely-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Officely Rate Limits
  slug: officely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Officely API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 6
  slug: officely-rules
scopes:
- name: Officely Scopes
  scope_count: 2
  slug: officely-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    base: 62.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 72.4
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Officely Authentication
  slug: officely-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Officely Domain Security
  slug: officely-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Officely Trust Center
  slug: officely-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: officely-export-work-statuses
  slug: officely-export-work-statuses
  url: https://artifacts.apis.io/officely/skills/officely-export-work-statuses.md
- name: officely-office-attendance-report
  slug: officely-office-attendance-report
  url: https://artifacts.apis.io/officely/skills/officely-office-attendance-report.md
slug: officely
tags:
- Company
- Workplace Management
- Desk Booking
- Room Booking
- Hybrid Work
- Facilities
- MCP
- Webhook
website: https://getofficely.com/
---
