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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 406
  human_in_the_loop: 4
  name: jeCheck Agentic Access
  operation_count: 628
  slug: jecheck-io-agentic-access
  summary_line: 628 operations · 406 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that exposes every jeCheck API endpoint as a tool, plus resources and prompts, scoped to the connecting user's permissions. OAuth 2.1 with dynami
  name: jeCheck MCP Server
  slug: jecheck-mcp
- description: 'Free, open-source (Apache-2.0), read-only MCP server for iiko and Syrve restaurant back office: sales, food cost, voids, cash shifts, stock, labour cost and menu engineering through iikoServer OLAP re'
  name: iiko MCP
  slug: iiko-mcp
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Identify the token: the acting user, the company, the plan and the effective permissions. Call `GET /me` first to check that a key works.'
  name: jeCheck Account API
  slug: jecheck-io-account-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'The AI dispatcher follows work through to the end in Telegram: it asks assignees about stuck and overdue tasks and audit findings, takes answers (buttons, short phrases, photos) and applies them in je'
  name: jeCheck AI dispatcher API
  slug: jecheck-io-ai-dispatcher-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Audit analytics with the same numbers as the web analytics pages: company overview, location ranking and drill-down, checklist and question statistics, top violations, auditor strictness, plan fulfilm'
  name: jeCheck Analytics API
  slug: jecheck-io-analytics-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Planned audits: the calendar of scheduled inspections with computed statuses (planned, in progress, overdue, missed, done), audit plans and recurring series across locations, rescheduling, reassigning'
  name: jeCheck Audit planner API
  slug: jecheck-io-audit-planner-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Conducted audits (inspections by checklist): the audit journal with filters, the result card with sections, failed questions, comments and photos, PDF reports, deletion and submitting a new audit. Vis'
  name: jeCheck Audits API
  slug: jecheck-io-audits-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Closed-loop automation: scenarios that turn audit violations into corrective tasks (who fixes, deadline, photo "after", confirmation, reminders, escalation), and the loop steps of such tasks — upload '
  name: jeCheck Automation API
  slug: jecheck-io-automation-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: Plan, invoices and payer details — the same as Settings → Plan and billing. Companies in Russia can pay by bank transfer against an invoice (legal entities and sole proprietors, 3 months minimum). Car
  name: jeCheck Billing API
  slug: jecheck-io-billing-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Audit checklists and their folders: list, read the full structure (sections, questions, answer types, weights, photo requirements, display conditions), create a checklist from a JSON structure, edit, '
  name: jeCheck Checklists API
  slug: jecheck-io-checklists-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: Custom dashboards of cards built from the metrics catalog (audits, tasks, HACCP, schedule…). List and read dashboards, get computed card data (always limited by the viewer's permissions and locations)
  name: jeCheck Dashboards API
  slug: jecheck-io-dashboards-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Knowledge tests for employees: build tests and questions, assign them to people, positions or locations, read results, grade open answers — and take assigned tests as the acting user. Results are limi'
  name: jeCheck Employee testing API
  slug: jecheck-io-employee-testing-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Employees of the company: list with filters, employee cards, adding and editing employees, deactivation, passwords and invitations, the positions directory. Visibility follows `users.view` (employees '
  name: jeCheck Employees API
  slug: jecheck-io-employees-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Equipment register (passport, QR code, files, warranty, meters, IoT sensors), work orders for breakdowns, planned maintenance and mandatory inspections (assign staff, a team or an outside contractor, '
  name: jeCheck Equipment & maintenance API
  slug: jecheck-io-equipment-maintenance-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'The company “Events” feed — what happens at locations without sending push notifications: routine problems and failures, department tasks no one took, task status changes, employees who did not clock '
  name: jeCheck Events API
  slug: jecheck-io-events-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: The setup checklist that guides a new company through jeCheck (locations, employees, checklists, the mobile app, the first audit, who fixes violations, the audit plan) and booking a free call with a j
  name: jeCheck Getting started API
  slug: jecheck-io-getting-started-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: Guest reviews of locations collected from map services (Yandex Maps, 2GIS, TripAdvisor, Delivery Club) with sentiment analysis, and customer appeals from the company Telegram / WhatsApp bot with repli
  name: jeCheck Guest feedback API
  slug: jecheck-io-guest-feedback-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Food-safety journals (HACCP): today''s checks per location, journal entries with automatic limit checks, deviations with corrective actions, registries (equipment, suppliers, verification, medical book'
  name: jeCheck HACCP API
  slug: jecheck-io-haccp-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Search and read the jeCheck help center (jecheck.io/docs): how features work, where settings are, rules for scores, permissions and plans. Articles are returned in Markdown, in English by default. Ava'
  name: jeCheck Help center API
  slug: jecheck-io-help-center-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Employee HR records: the HR card, personal data, HR documents, hiring with onboarding checklists, transfers, dismissal and absences (vacations, sick leave). Permissions apply to the employee''s locatio'
  name: jeCheck HR API
  slug: jecheck-io-hr-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Company knowledge base: folders, documents with published versions, read acknowledgements and editing. Visibility follows the document and folder permissions of the acting user ("who can view / who ca'
  name: jeCheck Instructions API
  slug: jecheck-io-instructions-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'The jeCheck partner (integrator or consultant) connected to your company: see who it is, approve or decline partner access requests, allow or close the partner''s sign-in to your account, read the part'
  name: jeCheck jeCheck partner API
  slug: jecheck-io-jecheck-partner-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Locations (venues, stores, branches) and regions: the list the token can see, location cards, staff and managers. Location ids are used as filters across the whole API. Creating and editing locations '
  name: jeCheck Locations API
  slug: jecheck-io-locations-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Mystery shopper visits without an app: create visits with a personal link for a guest, review submitted questionnaires with automatic fraud flags, accept a visit into a regular audit, manage the guest'
  name: jeCheck Mystery shopper API
  slug: jecheck-io-mystery-shopper-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'In-app notifications of the acting user (the bell in the web app and the Notifications screen in the mobile app): list, unread count, mark as read, and personal notification settings. Push is the main'
  name: jeCheck Notifications API
  slug: jecheck-io-notifications-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Two-way sync of staff clock records and shift schedules with the iiko POS system: connect with an iiko API key, link locations to iiko venues and employees to iiko employees, set sync rules (send cloc'
  name: jeCheck POS integration (iiko) API
  slug: jecheck-io-pos-integration-iiko-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: Business processes (purchase, repair, refund…) with a request form and an approval route. Submit requests, see what waits for your decision, approve, return, reject, delegate, complete and track the r
  name: jeCheck Processes & requests API
  slug: jecheck-io-processes-requests-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: Projects with task numbers (KEY-N), sections, board columns, milestones, custom fields, members with project roles, external guests, status updates and automation rules. Access follows the project rol
  name: jeCheck Projects API
  slug: jecheck-io-projects-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Recurring projects such as month-end closing: a template of items with due dates in working days relative to the period anchor date (e.g. the last day of the month), owners (a person, a team, a positi'
  name: jeCheck Recurring projects API
  slug: jecheck-io-recurring-projects-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'The permission catalog, company roles, effective permissions of an employee and the access log. Changes follow the delegation rules of the web app: a non-administrator can grant only permissions they '
  name: jeCheck Roles & permissions API
  slug: jecheck-io-roles-permissions-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Shift routines (SOPs without scores): routine templates with sections, steps and schedules; runs at locations with step marks, photos, completion and manager review. Visibility follows location permis'
  name: jeCheck Routines API
  slug: jecheck-io-routines-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Staff schedule: shifts, publishing, open shifts, clock-in/out with breaks, who is on shift now, attendance records, timesheet, absences and shift swaps, availability, KPI and payroll. Location permiss'
  name: jeCheck Schedule & attendance API
  slug: jecheck-io-schedule-attendance-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Tasks and corrective actions: create, assign, comment, attach files, move through statuses. Visibility follows the web app: the token sees tasks of its locations (`tasks.view_all`), its teams, its pro'
  name: jeCheck Tasks API
  slug: jecheck-io-tasks-api
- baseURL: https://app.jecheck.io/api/ext/v1
  baseurl_source: declared
  description: 'Departments and teams (maintenance, IT, cleaning…): members and heads, served locations, task queue and its distribution, team schedule, QR request points. `org.view` sees all teams, a team head sees '
  name: jeCheck Teams API
  slug: jecheck-io-teams-api
artifact_total: 48
common:
- group: build
  href: https://artifacts.apis.io/jecheck-io/integrations/jecheck-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jecheck-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/jecheck-io/agentic-access/jecheck-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jecheck-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jecheck-io/rate-limits/jecheck-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jecheck-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jecheck-io/plans/jecheck-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jecheck-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/rules/jecheck-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jecheck-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/json-ld/jecheck-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jecheck-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jecheck-io/vocabulary/jecheck-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jecheck-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jecheck-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/data-model/jecheck-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jecheck-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jecheck-io/changelog/jecheck-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jecheck-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/conventions/jecheck-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jecheck-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/conventions/jecheck-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jecheck-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jecheck-io/authentication/jecheck-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jecheck-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jecheck-io/scopes/jecheck-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jecheck-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/lifecycle/jecheck-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jecheck-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/errors/jecheck-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jecheck-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/errors/jecheck-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jecheck-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jecheck-io/conformance/jecheck-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jecheck-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jecheck-io/llms/jecheck-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jecheck-io-llms.txt
- group: build
  href: https://artifacts.apis.io/jecheck-io/mcp/jecheck-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jecheck-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jecheck-io/well-known/jecheck-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jecheck-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jecheck-io/hosts/jecheck-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jecheck-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/jecheck-io/vendors/jecheck-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jecheck-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/jecheck-io/packages/jecheck-io-packages.yml
  title: ''
  type: SDKs
  url: packages/jecheck-io-packages.yml
- group: build
  href: https://artifacts.apis.io/jecheck-io/packages/jecheck-io-packages.yml
  title: ''
  type: Packages
  url: packages/jecheck-io-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://jecheck.io/product/team
- group: auth
  href: https://artifacts.apis.io/jecheck-io/security/jecheck-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jecheck-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jecheck.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jecheck.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://jecheck.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://jecheck.io/developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://jecheck.io/developers/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://jecheck.io/developers/changelog
- group: company
  title: ''
  type: Blog
  url: https://jecheck.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jecheck.io/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://jecheck.io/community/roadmap
- group: operate
  title: ''
  type: Support
  url: https://jecheck.io/community
- group: start
  title: ''
  type: Login
  url: https://app.jecheck.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.jecheck.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jecheck.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jecheck.io/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jecheck-io
- group: agent
  href: https://artifacts.apis.io/jecheck-io/mcp/jecheck-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jecheck-io-mcp.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jecheck.io/en/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://jecheck.io/en/privacy
created: '2026-12-25'
description: 'jeCheck is a checklist, audit and operations platform for restaurant, cafe, retail, hotel and fitness chains: mobile audits and a checklist builder, an audit planner, tasks and projects, routines, electronic HACCP logs, mystery shopper, staff schedules and payroll, employee testing and a knowledge base, analytics and AI-assisted reporting, with an iiko POS integration. On the Enterprise plan it exposes a REST API (app.jecheck.io/api/ext/v1) and a remote MCP server for AI assistants, authenticated with company keys, personal tokens or OAuth 2.1. It also publishes iiko MCP, a free, open-source (Apache-2.0), read-only MCP server that lets Claude and ChatGPT query iiko / Syrve restaurant back-office reports. The MCP registry listed it as "iiko MCP (by jeCheck)".'
image: https://jecheck.io/marketing/og/og-ru.png
json_schemas:
- name: PageMeta
  property_count: 4
  slug: jecheck-io-page-meta
jsonld:
- class_count: 2
  name: Jecheck Io Context
  property_count: 5
  slug: jecheck-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.jecheck.io over streamable HTTP requiring OAuth; 626 tools listed.
  name: jeCheck MCP Server
  slug: jecheck-mcp-server
- description: Remote MCP server at iiko-mcp.jecheck.io requiring OAuth; 21 tools listed.
  name: iiko MCP (by jeCheck)
  slug: iiko-mcp-by-jecheck
modified: '2026-12-25'
name: jeCheck
nav: Providers
network: true
overview: 'jeCheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account API, AI dispatcher API, Analytics API, and 31 more. Tagged areas include Company, Checklists, Audit, Restaurant, and HACCP.


  The jeCheck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  jeCheck''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: jeCheck Plans Pricing
  plan_count: 3
  slug: jecheck-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: jeCheck Rate Limits
  slug: jecheck-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: jeCheck API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 5
  slug: jecheck-io-rules
scopes:
- name: jeCheck Scopes
  scope_count: 3
  slug: jecheck-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: jeCheck Authentication
  slug: jecheck-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: jeCheck Domain Security
  slug: jecheck-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: jecheck-io-audit-follow-up
  slug: jecheck-io-audit-follow-up
  url: https://artifacts.apis.io/jecheck-io/skills/jecheck-io-audit-follow-up.md
- name: jecheck-io-haccp-daily-check
  slug: jecheck-io-haccp-daily-check
  url: https://artifacts.apis.io/jecheck-io/skills/jecheck-io-haccp-daily-check.md
- name: jecheck-io-overdue-tasks-digest
  slug: jecheck-io-overdue-tasks-digest
  url: https://artifacts.apis.io/jecheck-io/skills/jecheck-io-overdue-tasks-digest.md
slug: jecheck-io
tags:
- Company
- Checklists
- Audit
- Restaurant
- HACCP
- Operations Management
- Workforce Management
- MCP
- iiko
- Food Safety
website: https://jecheck.io/
---
