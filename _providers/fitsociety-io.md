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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 315
  human_in_the_loop: 5
  name: FITsociety Agentic Access
  operation_count: 560
  slug: fitsociety-io-agentic-access
  summary_line: 560 operations · 315 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server over stateless HTTP JSON-RPC that lets approved AI clients (Claude, ChatGPT, Cursor, Codex, Gemini) use permissioned FITsociety tools for company/coach workflows a
  name: FITsociety MCP Server
  slug: fitsociety-mcp-server
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read bookable availability slots and signed availability tokens.
  name: FITsociety Availability API
  slug: fitsociety-io-availability-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Manage coach and location availability templates used to derive bookable slots.
  name: FITsociety Availability Management API
  slug: fitsociety-io-availability-management-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read and manage Public API bookings.
  name: FITsociety Bookings API
  slug: fitsociety-io-bookings-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read Public API calendar events.
  name: FITsociety Calendar Events API
  slug: fitsociety-io-calendar-events-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read recurring bookings, booking requests, calendar tasks, and availability closure metadata.
  name: FITsociety Calendar Extensions API
  slug: fitsociety-io-calendar-extensions-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read and manage event types and event templates used by calendar availability and bookings.
  name: FITsociety Calendar Templates API
  slug: fitsociety-io-calendar-templates-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Schedule and cancel client check-ups and read their status and submissions.
  name: FITsociety Check Ups API
  slug: fitsociety-io-check-ups-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Create and manage clients through the Public API using Bearer access tokens.
  name: FITsociety Clients API
  slug: fitsociety-io-clients-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Retrieve coaches for the authenticated company via integrations.
  name: FITsociety Coaches API
  slug: fitsociety-io-coaches-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read and manage company profile metadata and locations.
  name: FITsociety Company Catalog API
  slug: fitsociety-io-company-catalog-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read and manage direct and group chat conversations through the Public API.
  name: FITsociety Conversations API
  slug: fitsociety-io-conversations-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read company-wide and client-scoped credit allocations and mutations, and adjust credits.
  name: FITsociety Credits API
  slug: fitsociety-io-credits-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read a gift card balance or access a receipt using a customer link.
  name: FITsociety Customer point of sale API
  slug: fitsociety-io-customer-point-of-sale-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read client document and folder metadata, register external document links, update metadata, and archive documents from Public API listings. Binary upload, permanent deletion, and company-wide documen
  name: FITsociety Documents API
  slug: fitsociety-io-documents-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Create and monitor asynchronous company exports through Public API Bearer endpoints.
  name: FITsociety Exports API
  slug: fitsociety-io-exports-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read invoices, transactions, products, subscriptions, and memberships, and manage finance actions.
  name: FITsociety Finance API
  slug: fitsociety-io-finance-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read, create, update, and archive company form templates.
  name: FITsociety Forms API
  slug: fitsociety-io-forms-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read client goal summaries.
  name: FITsociety Goals API
  slug: fitsociety-io-goals-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read habits and habit entries.
  name: FITsociety Habits API
  slug: fitsociety-io-habits-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Public API token health checks.
  name: FITsociety Health API
  slug: fitsociety-io-health-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Assign intake forms and read client intake assignments and submissions.
  name: FITsociety Intakes API
  slug: fitsociety-io-intakes-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Manage CRM leads and record follow-up.
  name: FITsociety Leads API
  slug: fitsociety-io-leads-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read and write client measurement entries.
  name: FITsociety Measurements API
  slug: fitsociety-io-measurements-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Public API OAuth endpoints for server-to-server client credentials.
  name: FITsociety OAuth API
  slug: fitsociety-io-oauth-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Inspect Public API client context, capabilities, scopes, and audit logs.
  name: FITsociety Platform API
  slug: fitsociety-io-platform-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read client progress photo metadata and short-lived signed media URLs.
  name: FITsociety Progress Photos API
  slug: fitsociety-io-progress-photos-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read aggregate attendance, revenue, and retention summaries.
  name: FITsociety Reports API
  slug: fitsociety-io-reports-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Read and manage retention rules, members, and action approvals.
  name: FITsociety Retention Planner API
  slug: fitsociety-io-retention-planner-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Manage outbound webhook subscriptions and inspect delivery attempts through Public API Bearer endpoints.
  name: FITsociety Webhooks API
  slug: fitsociety-io-webhooks-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Workout libraries, programmes, client plans, calendars, sessions, groups, settings and progress. AI operations are excluded.
  name: FITsociety Workout API
  slug: fitsociety-io-workout-api
- baseURL: https://api.fitsociety.io
  baseurl_source: declared
  description: Manage dashboard to-dos, assignment, and comments.
  name: FITsociety To Dos API
  slug: fitsociety-io-to-dos-api
artifact_total: 52
asyncapis:
- description: ''
  name: Fitsociety Io Webhooks
  slug: fitsociety-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fitsociety-io/agentic-access/fitsociety-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fitsociety-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fitsociety-io/rate-limits/fitsociety-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fitsociety-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fitsociety-io/plans/fitsociety-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fitsociety-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/rules/fitsociety-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fitsociety-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/json-ld/fitsociety-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fitsociety-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fitsociety-io/vocabulary/fitsociety-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fitsociety-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fitsociety-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/asyncapi/fitsociety-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fitsociety-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/data-model/fitsociety-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fitsociety-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fitsociety-io/changelog/fitsociety-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fitsociety-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/conventions/fitsociety-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fitsociety-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/conventions/fitsociety-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fitsociety-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fitsociety-io/scopes/fitsociety-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fitsociety-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fitsociety-io/lifecycle/fitsociety-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fitsociety-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/lifecycle/fitsociety-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fitsociety-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/errors/fitsociety-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fitsociety-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fitsociety-io/conformance/fitsociety-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fitsociety-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fitsociety-io/llms/fitsociety-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitsociety-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fitsociety-io/a2a/fitsociety-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fitsociety-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/fitsociety-io/mcp/fitsociety-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fitsociety-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fitsociety-io/mcp/fitsociety-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fitsociety-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fitsociety-io/well-known/fitsociety-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitsociety-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fitsociety-io/hosts/fitsociety-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fitsociety-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fitsociety-io/integrations/fitsociety-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fitsociety-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fitsociety-io/vendors/fitsociety-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fitsociety-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fitsociety-io/packages/fitsociety-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fitsociety-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fitsociety-io/packages/fitsociety-io-packages.yml
  title: ''
  type: Packages
  url: packages/fitsociety-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fitsociety-io/authentication/fitsociety-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fitsociety-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fitsociety-io/security/fitsociety-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitsociety-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitsociety.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fitsociety.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fitsociety.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fitsociety.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fitsociety.io/public-api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://fitsociety.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fitsociety.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitsociety.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitsociety.io/terms-and-conditions
- group: operate
  title: ''
  type: Roadmap
  url: https://wishlist.fitsociety.io/en/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fitsociety.io/changelog
- group: operate
  title: ''
  type: ChangeLog
  url: https://wishlist.fitsociety.io/en/updates
- group: start
  title: ''
  type: SignUp
  url: https://coach.fitsociety.io/coach/register?language=en
- group: operate
  title: ''
  type: Support
  url: https://help.fitsociety.io/en
- group: company
  title: ''
  type: Newsroom
  url: https://fitsociety.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fitsociety
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fitsocietynl/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@FitsocietyNl
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fitsociety.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://fitsociety.io/integrations
- group: company
  title: ''
  type: Partners
  url: https://fitsociety.io/partners
created: '2026-12-25'
description: 'FITsociety is a Netherlands-based software platform for personal trainers, coaches and gyms: scheduling of sessions and classes, workout and nutrition plans delivered in a member app, CRM and leads, memberships, subscriptions, credits, invoicing and payments, forms, check-ups, progress tracking and reporting. Developers integrate through the FITsociety Public API (OAuth client-credentials, server-to-server REST under /public/v1 with webhooks and async exports), an access-device API for gates, and a remote OAuth-protected MCP server that lets approved AI assistants act on company or client data with module-level grants and consent.'
image: https://fitsociety.io/fitsociety/img/og-logo.jpg
json_schemas:
- name: PublicWorkoutSourceGETAppV1WorkoutClientProgrammeCalendarResponse200
  property_count: 8
  slug: fitsociety-io-public-workout-source-getapp-v1-workout-client-programme-calendar-response200
- name: PublicWorkoutSourceGETAppV1WorkoutClientTrainingSectionResponse200
  property_count: 13
  slug: fitsociety-io-public-workout-source-getapp-v1-workout-client-training-section-response200
- name: PublicWorkoutSourceGETAppV1WorkoutPlansClientAssignedTemplateIdSessionDetailResponse200
  property_count: 12
  slug: fitsociety-io-public-workout-source-getapp-v1-workout-plans-client-assigned-template-id-session-detail-response200
- name: PublicWorkoutSourceGETAppV1WorkoutPlansClientTemplateWithProgressTemplateIdResponse200
  property_count: 22
  slug: fitsociety-io-public-workout-source-getapp-v1-workout-plans-client-template-with-progress-template-id-response200
- name: PublicWorkoutSourceGETAppV1WorkoutPlansTemplatePlanIdResponse200
  property_count: 6
  slug: fitsociety-io-public-workout-source-getapp-v1-workout-plans-template-plan-id-response200
- name: PublicWorkoutSourcePUTAppV1WorkoutPlansPlanIdCalendarScheduleResponse200
  property_count: 2
  slug: fitsociety-io-public-workout-source-putapp-v1-workout-plans-plan-id-calendar-schedule-response200
jsonld:
- class_count: 120
  name: Fitsociety Io Context
  property_count: 472
  slug: fitsociety-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fitsociety.io requiring OAuth; 174 tools listed.
  name: FITsociety MCP Server
  slug: fitsociety-mcp-server
modified: '2026-12-25'
name: FITsociety
nav: Providers
network: true
overview: 'FITsociety publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Availability API, Availability Management API, Bookings API, and 29 more. Tagged areas include Company, Fitness, Personal Training, Gym Management, and Scheduling.


  The FITsociety catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FITsociety''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: FITsociety Plans Pricing
  plan_count: 3
  slug: fitsociety-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: FITsociety Rate Limits
  slug: fitsociety-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: FITsociety API Rules
  rule_count: 64
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 19
  slug: fitsociety-io-rules
scopes:
- name: FITsociety Scopes
  scope_count: 84
  slug: fitsociety-io-scopes
  summary_line: 84 scopes
score:
  band: exemplar
  composite: 74.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 12.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 63.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.08
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: FITsociety Authentication
  slug: fitsociety-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: FITsociety Domain Security
  slug: fitsociety-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: book-a-client
  slug: fitsociety-io-book-a-client
  url: https://artifacts.apis.io/fitsociety-io/skills/fitsociety-io-book-a-client.md
- name: onboard-a-client
  slug: fitsociety-io-onboard-a-client
  url: https://artifacts.apis.io/fitsociety-io/skills/fitsociety-io-onboard-a-client.md
- name: run-an-export
  slug: fitsociety-io-run-an-export
  url: https://artifacts.apis.io/fitsociety-io/skills/fitsociety-io-run-an-export.md
- name: subscribe-to-webhooks
  slug: fitsociety-io-subscribe-to-webhooks
  url: https://artifacts.apis.io/fitsociety-io/skills/fitsociety-io-subscribe-to-webhooks.md
slug: fitsociety-io
tags:
- Company
- Fitness
- Personal Training
- Gym Management
- Scheduling
- Booking
- CRM
- Membership
- Payments
- Health
- MCP
- Webhook
website: https://fitsociety.io/
---
