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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 451
  human_in_the_loop: 7
  name: Flyra Agentic Access
  operation_count: 635
  slug: flyra-io-agentic-access
  summary_line: 635 operations · 451 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Run any action by name. Every operation under the other tags with a path under `/actions/` is one of these.
  name: Flyra Actions API
  slug: flyra-io-actions-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: An agency key reading, and with write access changing, the businesses it manages.
  name: Flyra Agencies API
  slug: flyra-io-agencies-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Agreements and their templates.
  name: Flyra Agreements API
  slug: flyra-io-agreements-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: 'Automations: list, switch on and off, inspect runs.'
  name: Flyra Automations API
  slug: flyra-io-automations-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Bulk actions across many records. The scope follows the `entity` argument.
  name: Flyra Bulk API
  slug: flyra-io-bulk-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Call history and transcripts (read-only; the API does not place calls).
  name: Flyra Calls API
  slug: flyra-io-calls-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Customer records — the people you do work for.
  name: Flyra Customers API
  slug: flyra-io-customers-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Send email and read email threads.
  name: Flyra Email API
  slug: flyra-io-email-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Your team (read-only).
  name: Flyra Employees API
  slug: flyra-io-employees-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Equipment records.
  name: Flyra Equipment API
  slug: flyra-io-equipment-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: 'Estimates: create, list, and text them to the customer.'
  name: Flyra Estimates API
  slug: flyra-io-estimates-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Business expenses.
  name: Flyra Expenses API
  slug: flyra-io-expenses-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Public lead forms.
  name: Flyra Forms API
  slug: flyra-io-forms-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Invoices, payment links and payments.
  name: Flyra Invoices API
  slug: flyra-io-invoices-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Create, schedule, dispatch, and cancel jobs.
  name: Flyra Jobs API
  slug: flyra-io-jobs-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Sales pipeline — capture, list, and advance leads.
  name: Flyra Leads API
  slug: flyra-io-leads-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Door-knocking pins, pin types and rep territories.
  name: Flyra Map API
  slug: flyra-io-map-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Pay rates, overrides and period pay.
  name: Flyra Payroll API
  slug: flyra-io-payroll-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Review requests and results.
  name: Flyra Reviews API
  slug: flyra-io-reviews-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Cross-record search and fetch, and the org this key belongs to.
  name: Flyra Search API
  slug: flyra-io-search-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Your price book / service catalog (read-only).
  name: Flyra Services API
  slug: flyra-io-services-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Organization, message and email settings, pipelines, roles.
  name: Flyra Settings API
  slug: flyra-io-settings-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: 'Recurring subscriptions: list, read, create.'
  name: Flyra Subscriptions API
  slug: flyra-io-subscriptions-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Team tasks.
  name: Flyra Tasks API
  slug: flyra-io-tasks-api
- baseURL: https://app.flyra.io
  baseurl_source: declared
  description: Send texts (SMS/MMS) from the org's own line, read the inbox and threads, reply.
  name: Flyra Texting API
  slug: flyra-io-texting-api
artifact_total: 35
common:
- group: build
  href: https://artifacts.apis.io/flyra-io/integrations/flyra-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flyra-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/flyra-io/agentic-access/flyra-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flyra-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/flyra-io/rate-limits/flyra-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flyra-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flyra-io/plans/flyra-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flyra-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/rules/flyra-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flyra-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/json-ld/flyra-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flyra-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flyra-io/vocabulary/flyra-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flyra-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/data-model/flyra-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flyra-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flyra-io/changelog/flyra-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flyra-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/conventions/flyra-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flyra-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/conventions/flyra-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flyra-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flyra-io/authentication/flyra-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flyra-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flyra-io/scopes/flyra-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flyra-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.flyra.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flyra.io
- group: design
  href: https://artifacts.apis.io/flyra-io/lifecycle/flyra-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flyra-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/errors/flyra-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flyra-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flyra-io/conformance/flyra-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyra-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/flyra-io/overlays/flyra-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flyra-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flyra-io/llms/flyra-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyra-io-llms.txt
- group: build
  href: https://artifacts.apis.io/flyra-io/mcp/flyra-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/flyra-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flyra-io/mcp/flyra-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flyra-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flyra-io/well-known/flyra-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flyra-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flyra-io/hosts/flyra-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flyra-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyra-io/vendors/flyra-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flyra-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.flyra.io/mcp
- group: auth
  href: https://artifacts.apis.io/flyra-io/security/flyra-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyra-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyra.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.flyra.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.flyra.io/openapi.json
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.flyra.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://flyra.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://flyra.io/sign-up?promo=freetrial
- group: start
  title: ''
  type: Login
  url: https://app.flyra.io/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyra.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flyra.io/terms
- group: operate
  title: ''
  type: Contact
  url: https://flyra.io/contact
- group: operate
  title: ''
  type: Changelog
  url: https://flyra.io/updates
created: '2026-12-25'
description: Flyra is a backend platform for service businesses that unifies leads, scheduling, estimates, jobs, payments and team reporting in one workspace. The product covers a lead inbox and pipeline, a schedule and job board, tiered estimates with Tap-to-Pay card payments, recurring subscriptions, a door-to-door canvassing map, workflow automations, timesheets and payroll, leaderboards and an iOS/Android mobile app, with first-party connections to QuickBooks, Stripe, Meta lead ads and AI assistants (Claude, ChatGPT, Grok) and a documented REST API and webhooks at developers.flyra.io.
image: https://flyra.io/share-card.png?v=2026-09-22
json_schemas:
- name: RecordedPayment
  property_count: 8
  slug: flyra-io-recorded-payment
jsonld:
- class_count: 7
  name: Flyra Io Context
  property_count: 71
  slug: flyra-io-context
layout: provider
mcp_servers:
- description: Model Context Protocol server for the Flyra CRM. Documented at mcp.flyra.io and developers.flyra.io/mcp. One remote endpoint over Streamable HTTP (MCP spec 2025-11-25), 596 tools across 12 areas, auth
  name: Flyra MCP server
  slug: flyra-mcp-server
modified: '2026-12-25'
name: Flyra
nav: Providers
network: true
overview: 'Flyra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Actions API, Agencies API, Agreements API, and 22 more. Tagged areas include Field Service Management, Service Business, CRM, Scheduling, and Job.


  The Flyra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flyra''s developer surface includes changelog, authentication, getting-started guide, API reference, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Flyra Plans Pricing
  plan_count: 3
  slug: flyra-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Flyra Rate Limits
  slug: flyra-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Flyra API Rules
  rule_count: 63
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 12
  slug: flyra-io-rules
scopes:
- name: Flyra Scopes
  scope_count: 41
  slug: flyra-io-scopes
  summary_line: 41 scopes
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.77
  coverage:
    artifact_dirs: 31
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Flyra Authentication
  slug: flyra-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flyra Domain Security
  slug: flyra-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyra-io
tags:
- Field Service Management
- Service Business
- CRM
- Scheduling
- Job
- Estimates
- Payments
- Automation
- Leads
- Mobile App
website: https://flyra.io/
---
