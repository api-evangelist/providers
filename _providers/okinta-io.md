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
  - sandbox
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 210
  human_in_the_loop: 0
  name: Okinta Agentic Access
  operation_count: 349
  slug: okinta-io-agentic-access
  summary_line: 349 operations · 210 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that exposes Okinta API operations as tools for Claude, ChatGPT, Cursor, VS Code Copilot, Codex, Gemini and Windsurf. Authenticated with an Okinta API key as a Bear
  name: Okinta MCP Server
  slug: okinta-mcp-server
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Information about the API key in use.
  name: Okinta Account API
  slug: okinta-io-account-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Who did what in the workspace (Team).
  name: Okinta Activity log API
  slug: okinta-io-activity-log-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: 'What the Okinta assistant remembers about you between chats (Home → Brain → AI memory): preferences, facts and lessons. Personal to the person who created the key. Read and delete only.'
  name: Okinta AI memory API
  slug: okinta-io-ai-memory-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: 'Automations (Automations app): a When trigger and the steps that follow. Create from a template, change the flow under `…/flow`, run it now and read its run history.'
  name: Okinta Automations API
  slug: okinta-io-automations-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Pages where people book a time with you (Pages → Appointments).
  name: Okinta Booking pages API
  slug: okinta-io-booking-pages-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Times booked through your booking pages, with the answers given.
  name: Okinta Bookings API
  slug: okinta-io-bookings-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Categories (colors) of the workspace calendar.
  name: Okinta Calendar categories API
  slug: okinta-io-calendar-categories-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Your calendar events in this workspace. Personal to the person who created the key.
  name: Okinta Calendar events API
  slug: okinta-io-calendar-events-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: People and companies in your CRM.
  name: Okinta Contacts API
  slug: okinta-io-contacts-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Categories for your content items.
  name: Okinta Content categories API
  slug: okinta-io-content-categories-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: 'Blog posts, newsletters and social posts (Audience → Content creation). Blogs: `POST /content-items/{id}/publish`; newsletters: `POST …/send`; social posts: `POST …/social-publish`, one network at a t'
  name: Okinta Content items API
  slug: okinta-io-content-items-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Conversations with your contacts (Audience → Conversations). They are answered in the app.
  name: Okinta Conversations API
  slug: okinta-io-conversations-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Discount codes and automatic discounts (Products → Coupons).
  name: Okinta Coupons API
  slug: okinta-io-coupons-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Learners enrolled in a course (Products → Digital).
  name: Okinta Course enrollments API
  slug: okinta-io-course-enrollments-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Lessons inside a course module (Products → Digital → course editor).
  name: Okinta Course lessons API
  slug: okinta-io-course-lessons-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Sections inside a course (Products → Digital → course editor).
  name: Okinta Course modules API
  slug: okinta-io-course-modules-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Online courses (Products → Digital). Lessons are built in the course editor; publish with `POST /courses/{id}/publish`.
  name: Okinta Courses API
  slug: okinta-io-courses-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Credit notes that cancel all or part of an invoice.
  name: Okinta Credit notes API
  slug: okinta-io-credit-notes-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Email designs (Audience → Content creation). Designs are made in the email editor.
  name: Okinta Email templates API
  slug: okinta-io-email-templates-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Categories for expenses (Finances → Expenses). Shared across the workspace.
  name: Okinta Expense categories API
  slug: okinta-io-expense-categories-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Purchases and bills recorded in Finances.
  name: Okinta Expenses API
  slug: okinta-io-expenses-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Assets you depreciate over time (Finances → Expenses).
  name: Okinta Fixed assets API
  slug: okinta-io-fixed-assets-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Answers sent through the forms on your website and funnels.
  name: Okinta Form submissions API
  slug: okinta-io-form-submissions-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Forms, surveys and quizzes (Pages → Forms). Publish with `POST /forms/{id}/publish` (same as the form builder).
  name: Okinta Forms API
  slug: okinta-io-forms-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: A contact's progress in a marketing funnel (Pages → Funnels).
  name: Okinta Funnel contacts API
  slug: okinta-io-funnel-contacts-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Marketing funnels (`client_pipelines`) and their canvas graph (`GET/PUT …/flow`, node CRUD under `…/nodes`).
  name: Okinta Funnels API
  slug: okinta-io-funnels-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Targets for a metric over a period (Home → Statistics).
  name: Okinta Goals API
  slug: okinta-io-goals-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Invoices issued from Finances.
  name: Okinta Invoices API
  slug: okinta-io-invoices-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Applications received for your job posts, with the applicant's details.
  name: Okinta Job applications API
  slug: okinta-io-job-applications-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Open positions (Team → Recruitment). Applications are not exposed.
  name: Okinta Job posts API
  slug: okinta-io-job-posts-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Terms, privacy policy and other legal pages. Publish with `POST /legal-pages/{id}/publish` to copy draft `content` into `published_content`.
  name: Okinta Legal pages API
  slug: okinta-io-legal-pages-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: 'Media library files (Pages → Website): list, upload (`POST` raw body, `POST /media-files/base64` with JSON, or `POST /media-files/uploads` for big videos up to 4 GB) and delete. Images, videos and PDF'
  name: Okinta Media files API
  slug: okinta-io-media-files-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Your notes (Home → Brain). Personal to the person who created the key.
  name: Okinta Notes API
  slug: okinta-io-notes-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Purchases made through your checkout.
  name: Okinta Orders API
  slug: okinta-io-orders-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Categories that group your products.
  name: Okinta Product categories API
  slug: okinta-io-product-categories-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Digital products, physical products and services you sell.
  name: Okinta Products API
  slug: okinta-io-products-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Cards on the boards of your projects.
  name: Okinta Project cards API
  slug: okinta-io-project-cards-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Projects of the workspace (Home → Projects).
  name: Okinta Projects API
  slug: okinta-io-projects-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Purchase orders sent to your suppliers.
  name: Okinta Purchase orders API
  slug: okinta-io-purchase-orders-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Quotes (estimates) from Finances.
  name: Okinta Quotes API
  slug: okinta-io-quotes-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Applicant cards on recruitment boards (Team → Recruitment).
  name: Okinta Recruitment kanban tasks API
  slug: okinta-io-recruitment-kanban-tasks-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Per-country or per-region rates for a tax rule (Settings → Taxes).
  name: Okinta Regional tax rates API
  slug: okinta-io-regional-tax-rates-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Your reminders (Calendar). Personal to the person who created the key.
  name: Okinta Reminders API
  slug: okinta-io-reminders-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Finance reports computed with the same rules as Finances → Reports in the app. Amounts are in your workspace currency (each document converted with its own exchange rate).
  name: Okinta Reports API
  slug: okinta-io-reports-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Shipping profiles (Settings → Shipping). Writes are owners and admins only.
  name: Okinta Shipping profiles API
  slug: okinta-io-shipping-profiles-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Your business and AI strategies (Home → Brain). Personal to the person who created the key.
  name: Okinta Strategies API
  slug: okinta-io-strategies-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Tags used to group contacts.
  name: Okinta Tags API
  slug: okinta-io-tags-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Personal Today tasks (Dashboard → Today). Only your own `user` tasks.
  name: Okinta Tasks API
  slug: okinta-io-tasks-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Tax setup (Settings → Taxes).
  name: Okinta Taxes API
  slug: okinta-io-taxes-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Pending invites (Team → Members). The signing-in link is emailed from the app when not in test mode.
  name: Okinta Team invitations API
  slug: okinta-io-team-invitations-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: People in your workspace, with their role.
  name: Okinta Team members API
  slug: okinta-io-team-members-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: URLs that receive workspace events (Settings → API → Webhooks). Owners and admins only.
  name: Okinta Webhook endpoints API
  slug: okinta-io-webhook-endpoints-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: Pages of your website and funnels (Pages → Website).
  name: Okinta Website pages API
  slug: okinta-io-website-pages-api
- baseURL: https://api.okinta.io/v1
  baseurl_source: declared
  description: The Workspace API from Okinta, for workspace.
  name: Okinta Workspace API
  slug: okinta-io-workspace-api
artifact_total: 76
asyncapis:
- description: ''
  name: Okinta Io Webhooks
  slug: okinta-io-webhooks
common:
- group: other
  title: ''
  type: Leadership
  url: https://okinta.okinta.io/en/team/members
- group: agent
  href: https://artifacts.apis.io/okinta-io/agentic-access/okinta-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/okinta-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/okinta-io/rate-limits/okinta-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/okinta-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/okinta-io/plans/okinta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okinta-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/rules/okinta-io-rules.yml
  title: ''
  type: Spectral
  url: rules/okinta-io-rules.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/json-ld/okinta-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/okinta-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/okinta-io/vocabulary/okinta-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/okinta-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/okinta-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/asyncapi/okinta-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/okinta-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/data-model/okinta-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/okinta-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/okinta-io/cli/okinta-io-cli.yml
  title: ''
  type: CLI
  url: cli/okinta-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/okinta-io/changelog/okinta-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/okinta-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/conventions/okinta-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/okinta-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/conventions/okinta-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/okinta-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/okinta-io/sandbox/okinta-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/okinta-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/okinta-io/security/okinta-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/okinta-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/okinta-io/scopes/okinta-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/okinta-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://okinta.io/en/documentation/api
- group: design
  href: https://artifacts.apis.io/okinta-io/lifecycle/okinta-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/okinta-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/errors/okinta-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/okinta-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/okinta-io/conformance/okinta-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/okinta-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/okinta-io/llms/okinta-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okinta-io-llms.txt
- group: build
  href: https://artifacts.apis.io/okinta-io/mcp/okinta-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/okinta-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/okinta-io/mcp/okinta-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/okinta-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/okinta-io/well-known/okinta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okinta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/okinta-io/hosts/okinta-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/okinta-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/okinta-io/integrations/okinta-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/okinta-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/okinta-io/vendors/okinta-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/okinta-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/okinta-io/packages/okinta-io-packages.yml
  title: ''
  type: SDKs
  url: packages/okinta-io-packages.yml
- group: build
  href: https://artifacts.apis.io/okinta-io/packages/okinta-io-packages.yml
  title: ''
  type: Packages
  url: packages/okinta-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/okinta-io/authentication/okinta-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/okinta-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/okinta-io/security/okinta-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/okinta-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/okinta-io/security/okinta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okinta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okinta.io/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://okinta.io/en/use-cases/developers
- group: docs
  title: ''
  type: Documentation
  url: https://okinta.io/en/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://okinta.io/en/documentation/api
- group: start
  title: ''
  type: GettingStarted
  url: https://okinta.io/en/documentation/get-started
- group: operate
  title: ''
  type: Support
  url: https://okinta.io/en/documentation/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://okinta.io/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://okinta.io/en/signup
- group: start
  title: ''
  type: Login
  url: https://okinta.io/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okinta.okinta.io/en/legal/terms/a1e999ea-d95a-40a4-a444-879c8175030e
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okinta.okinta.io/en/legal/privacy/a1e999ea-d95a-40a4-a444-879c8175030e
- group: operate
  title: ''
  type: ChangeLog
  url: https://okinta.io/en/documentation/versions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.okinta.io
- group: build
  title: ''
  type: CLI
  url: https://okinta.io/en/documentation/cli
- group: other
  title: ''
  type: AITransparency
  url: https://okinta.io/en/documentation/ai-agents/transparency
- group: other
  title: ''
  type: Subprocessors
  url: https://okinta.okinta.io/en/legal/privacy/a1e999ea-d95a-40a4-a444-879c8175030e
- group: other
  title: ''
  type: DataResidency
  url: https://okinta.okinta.io/en/legal/privacy/a1e999ea-d95a-40a4-a444-879c8175030e
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://okinta.okinta.io/en/legal/privacy/a1e999ea-d95a-40a4-a444-879c8175030e
created: '2026-12-25'
description: Okinta is an all-in-one business platform from Belgium for independents, freelancers, small and medium businesses and agencies, combining a website builder, CRM, social media inbox, quotes and Peppol e-invoicing, email marketing, sales funnels, booking pages, an online shop, online courses, projects, expenses, recruitment and an AI assistant in one workspace. Developers reach the same workspace data through a public REST API at api.okinta.io/v1 described by a published OpenAPI 3.1 document, a remote MCP server for AI assistants, signed webhooks and the okinta command-line tool. Okinta is operated by Lucas Barragan under the trade name Okinta (BE 0702.888.229).
image: https://okinta.io/og/okinta-en.png
json_schemas:
- name: BookingPageCreate
  property_count: 11
  slug: okinta-io-booking-page-create
- name: BookingPageUpdate
  property_count: 11
  slug: okinta-io-booking-page-update
- name: ExpenseCreate
  property_count: 19
  slug: okinta-io-expense-create
- name: Expense
  property_count: 29
  slug: okinta-io-expense
- name: ExpenseUpdate
  property_count: 19
  slug: okinta-io-expense-update
- name: Invoice
  property_count: 32
  slug: okinta-io-invoice
jsonld:
- class_count: 120
  name: Okinta Io Context
  property_count: 412
  slug: okinta-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.okinta.io over streamable HTTP requiring an API key; 11 tools listed.
  name: Okinta MCP Server
  slug: okinta-mcp-server
modified: '2026-12-25'
name: Okinta
nav: Providers
network: true
overview: 'Okinta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Account API, Activity log API, AI memory API, and 52 more. Tagged areas include Company, CRM, Invoicing, Email Marketing, and Website Builder.


  The Okinta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Okinta''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Okinta Plans Pricing
  plan_count: 3
  slug: okinta-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Okinta Rate Limits
  slug: okinta-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Okinta API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 11
  slug: okinta-io-rules
scopes:
- name: Okinta Scopes
  scope_count: 144
  slug: okinta-io-scopes
  summary_line: 144 scopes
score:
  band: exemplar
  composite: 72.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 17.9
      score: 52.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.4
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
    contract_quality: 81.2
    developer_ergonomics: 78.5
    discoverability: 76.7
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 54
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Okinta Authentication
  slug: okinta-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Okinta Domain Security
  slug: okinta-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Okinta Vulnerability Disclosure
  slug: okinta-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: okinta-io-incremental-sync
  slug: okinta-io-incremental-sync
  url: https://artifacts.apis.io/okinta-io/skills/okinta-io-incremental-sync.md
- name: okinta-io-quote-to-invoice
  slug: okinta-io-quote-to-invoice
  url: https://artifacts.apis.io/okinta-io/skills/okinta-io-quote-to-invoice.md
- name: okinta-io-run-automation
  slug: okinta-io-run-automation
  url: https://artifacts.apis.io/okinta-io/skills/okinta-io-run-automation.md
- name: okinta-io-webhook-setup
  slug: okinta-io-webhook-setup
  url: https://artifacts.apis.io/okinta-io/skills/okinta-io-webhook-setup.md
slug: okinta-io
tags:
- Company
- CRM
- Invoicing
- Email Marketing
- Website Builder
- E-Commerce
- Small Business
- MCP
- AI Assistant
- Webhook
website: https://okinta.io/en
---
