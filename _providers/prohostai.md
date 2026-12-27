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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 260
  human_in_the_loop: 4
  name: ProhostAI Agentic Access
  operation_count: 418
  slug: prohostai-agentic-access
  summary_line: 418 operations · 260 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Remote Streamable HTTP MCP server at connect.prohost.ai/mcp exposing the ProhostAI workspace to AI agents (Claude, Codex, ChatGPT), authenticated with OAuth 2.1 (PKCE, dynamic client registration) or '
  name: ProhostAI MCP Server
  slug: prohostai-mcp-server
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Agent runs API from ProhostAI, for agent runs.
  name: ProhostAI Agent runs API
  slug: prohostai-agent-runs-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Agent runtime API from ProhostAI, for agent runtime.
  name: ProhostAI Agent runtime API
  slug: prohostai-agent-runtime-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The AI Employee DMs API from ProhostAI, for ai employee dms.
  name: ProhostAI AI Employee DMs API
  slug: prohostai-ai-employee-dms-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The AI Employees API from ProhostAI, for ai employees.
  name: ProhostAI AI Employees API
  slug: prohostai-ai-employees-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Analytics API from ProhostAI, for analytics.
  name: ProhostAI Analytics API
  slug: prohostai-analytics-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Approvals API from ProhostAI, for approvals.
  name: ProhostAI Approvals API
  slug: prohostai-approvals-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Ask AI API from ProhostAI, for ask ai.
  name: ProhostAI Ask AI API
  slug: prohostai-ask-ai-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Booking Sites API from ProhostAI, for booking sites.
  name: ProhostAI Booking Sites API
  slug: prohostai-booking-sites-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Books API from ProhostAI, for books.
  name: ProhostAI Books API
  slug: prohostai-books-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Calendar API from ProhostAI, for calendar.
  name: ProhostAI Calendar API
  slug: prohostai-calendar-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Cleanings API from ProhostAI, for cleanings.
  name: ProhostAI Cleanings API
  slug: prohostai-cleanings-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The coding-sessions API from ProhostAI, for coding-sessions.
  name: ProhostAI Coding Sessions API
  slug: prohostai-coding-sessions-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Community API from ProhostAI, for community.
  name: ProhostAI Community API
  slug: prohostai-community-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Contacts API from ProhostAI, for contacts.
  name: ProhostAI Contacts API
  slug: prohostai-contacts-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Conversations API from ProhostAI, for conversations.
  name: ProhostAI Conversations API
  slug: prohostai-conversations-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The CRM API from ProhostAI, for crm.
  name: ProhostAI CRM API
  slug: prohostai-crm-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Customer Feedback API from ProhostAI, for customer feedback.
  name: ProhostAI Customer Feedback API
  slug: prohostai-customer-feedback-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Dashboard API from ProhostAI, for dashboard.
  name: ProhostAI Dashboard API
  slug: prohostai-dashboard-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Departments API from ProhostAI, for departments.
  name: ProhostAI Departments API
  slug: prohostai-departments-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Documents API from ProhostAI, for documents.
  name: ProhostAI Documents API
  slug: prohostai-documents-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Drive API from ProhostAI, for drive.
  name: ProhostAI Drive API
  slug: prohostai-drive-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Drive Docs API from ProhostAI, for drive docs.
  name: ProhostAI Drive Docs API
  slug: prohostai-drive-docs-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Drive Sheets API from ProhostAI, for drive sheets.
  name: ProhostAI Drive Sheets API
  slug: prohostai-drive-sheets-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Earnings API from ProhostAI, for earnings.
  name: ProhostAI Earnings API
  slug: prohostai-earnings-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Expenses API from ProhostAI, for expenses.
  name: ProhostAI Expenses API
  slug: prohostai-expenses-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Feature Board API from ProhostAI, for feature board.
  name: ProhostAI Feature Board API
  slug: prohostai-feature-board-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Followers API from ProhostAI, for followers.
  name: ProhostAI Followers API
  slug: prohostai-followers-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Gift Cards API from ProhostAI, for gift cards.
  name: ProhostAI Gift Cards API
  slug: prohostai-gift-cards-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Guest check-in forms API from ProhostAI, for guest check-in forms.
  name: ProhostAI Guest check-in forms API
  slug: prohostai-guest-check-in-forms-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Guests API from ProhostAI, for guests.
  name: ProhostAI Guests API
  slug: prohostai-guests-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Guidebook Pins API from ProhostAI, for guidebook pins.
  name: ProhostAI Guidebook Pins API
  slug: prohostai-guidebook-pins-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Guidebooks API from ProhostAI, for guidebooks.
  name: ProhostAI Guidebooks API
  slug: prohostai-guidebooks-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Inbound webhooks API from ProhostAI, for inbound webhooks.
  name: ProhostAI Inbound webhooks API
  slug: prohostai-inbound-webhooks-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Listing Tags API from ProhostAI, for listing tags.
  name: ProhostAI Listing Tags API
  slug: prohostai-listing-tags-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Listings API from ProhostAI, for listings.
  name: ProhostAI Listings API
  slug: prohostai-listings-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Memories API from ProhostAI, for memories.
  name: ProhostAI Memories API
  slug: prohostai-memories-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Notifications API from ProhostAI, for notifications.
  name: ProhostAI Notifications API
  slug: prohostai-notifications-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The OAuth 2.1 API from ProhostAI, for oauth 2.1.
  name: ProhostAI OAuth 2.1 API
  slug: prohostai-oauth-2-1-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The ops-actions API from ProhostAI, for ops-actions.
  name: ProhostAI Ops Actions API
  slug: prohostai-ops-actions-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Owners API from ProhostAI, for owners.
  name: ProhostAI Owners API
  slug: prohostai-owners-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Places API from ProhostAI, for places.
  name: ProhostAI Places API
  slug: prohostai-places-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The PriceLabs API from ProhostAI, for pricelabs.
  name: ProhostAI Price Labs API
  slug: prohostai-pricelabs-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Reservations API from ProhostAI, for reservations.
  name: ProhostAI Reservations API
  slug: prohostai-reservations-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Reviews API from ProhostAI, for reviews.
  name: ProhostAI Reviews API
  slug: prohostai-reviews-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Skills API from ProhostAI, for skills.
  name: ProhostAI Skills API
  slug: prohostai-skills-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Tasks API from ProhostAI, for tasks.
  name: ProhostAI Tasks API
  slug: prohostai-tasks-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Team API from ProhostAI, for team.
  name: ProhostAI Team API
  slug: prohostai-team-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Upsells API from ProhostAI, for upsells.
  name: ProhostAI Upsells API
  slug: prohostai-upsells-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Usage API from ProhostAI, for usage.
  name: ProhostAI Usage API
  slug: prohostai-usage-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Webhooks API from ProhostAI, for webhooks.
  name: ProhostAI Webhooks API
  slug: prohostai-webhooks-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The What's New API from ProhostAI, for what's new.
  name: ProhostAI What's New API
  slug: prohostai-what-s-new-api
- baseURL: https://connect.prohost.ai
  baseurl_source: declared
  description: The Workflows API from ProhostAI, for workflows.
  name: ProhostAI Workflows API
  slug: prohostai-workflows-api
artifact_total: 73
asyncapis:
- description: ''
  name: Prohostai Webhooks
  slug: prohostai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/prohostai/asyncapi/prohostai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prohostai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/prohostai/agentic-access/prohostai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prohostai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prohostai/rate-limits/prohostai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prohostai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prohostai/plans/prohostai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prohostai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prohostai/rules/prohostai-rules.yml
  title: ''
  type: Spectral
  url: rules/prohostai-rules.yml
- group: design
  href: https://artifacts.apis.io/prohostai/json-ld/prohostai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prohostai-context.jsonld
- group: design
  href: https://artifacts.apis.io/prohostai/vocabulary/prohostai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prohostai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prohostai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prohostai/data-model/prohostai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prohostai-data-model.yml
- group: design
  href: https://artifacts.apis.io/prohostai/conventions/prohostai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prohostai-conventions.yml
- group: design
  href: https://artifacts.apis.io/prohostai/conventions/prohostai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prohostai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://prohost.ai/security
- group: auth
  href: https://artifacts.apis.io/prohostai/scopes/prohostai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prohostai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/prohostai/lifecycle/prohostai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prohostai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prohostai/lifecycle/prohostai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prohostai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prohostai/errors/prohostai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prohostai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prohostai/conformance/prohostai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prohostai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prohostai/llms/prohostai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prohostai-llms.txt
- group: agent
  href: https://artifacts.apis.io/prohostai/llms/prohostai-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prohostai-connect-llms.txt
- group: build
  href: https://artifacts.apis.io/prohostai/mcp/prohostai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/prohostai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/prohostai/mcp/prohostai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prohostai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/prohostai/well-known/prohostai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prohostai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/prohostai/well-known/prohostai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prohostai-security.txt
- group: agent
  href: https://artifacts.apis.io/prohostai/well-known/prohostai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prohostai-well-known.yml
- group: other
  href: https://artifacts.apis.io/prohostai/hosts/prohostai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prohostai-hosts.yml
- group: build
  href: https://artifacts.apis.io/prohostai/integrations/prohostai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prohostai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prohostai/vendors/prohostai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prohostai-vendors.yml
- group: build
  href: https://artifacts.apis.io/prohostai/packages/prohostai-packages.yml
  title: ''
  type: SDKs
  url: packages/prohostai-packages.yml
- group: build
  href: https://artifacts.apis.io/prohostai/packages/prohostai-packages.yml
  title: ''
  type: Packages
  url: packages/prohostai-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://prohost.ai/apps/team
- group: start
  title: ''
  type: GettingStarted
  url: https://prohost.ai/learn/getting-started
- group: auth
  href: https://artifacts.apis.io/prohostai/authentication/prohostai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prohostai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://prohost.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://prohost.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://connect.prohost.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://connect.prohost.ai/docs/api
- group: company
  title: ''
  type: Blog
  url: https://prohost.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prohost.ai/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prohost.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prohost.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://prohost.ai/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prohostai
- group: operate
  title: ''
  type: HelpCenter
  url: https://prohost.ai/learn
- group: auth
  href: https://artifacts.apis.io/prohostai/security/prohostai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prohostai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prohostai/security/prohostai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prohostai-domain-security.yml
created: '2026-12-23'
description: ProhostAI is an AI workspace where teams and AI employees work together across messaging, tasks, docs, CRM, phone and integrations, with property-management tools (listings, reservations, cleanings, guidebooks, owner statements, dynamic pricing) for short-term rental operators. It publishes a scoped REST API at connect.prohost.ai with an OpenAPI 3.1 contract, signed webhooks, and a remote MCP server (OAuth 2.1 or API key) plus an npm stdio MCP package. Backed by Y Combinator.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: AgentRunCompleteRequest
  property_count: 24
  slug: prohostai-agent-run-complete-request
- name: NotificationSettingsResponseExternal
  property_count: 48
  slug: prohostai-notification-settings-response-external
- name: ReservationCreatedExternal
  property_count: 36
  slug: prohostai-reservation-created-external
- name: ReservationExternal
  property_count: 34
  slug: prohostai-reservation-external
- name: ReservationWithFinancialsExternal
  property_count: 35
  slug: prohostai-reservation-with-financials-external
- name: SendMessageExternal
  property_count: 11
  slug: prohostai-send-message-external
jsonld:
- class_count: 120
  name: Prohostai Context
  property_count: 334
  slug: prohostai-context
layout: provider
mcp_servers:
- description: Remote MCP server at connect.prohost.ai over streamable HTTP requiring OAuth; 1060 tools listed.
  name: ProhostAI MCP Server
  slug: prohostai-mcp-server
modified: '2026-12-23'
name: ProhostAI
nav: Providers
network: true
overview: 'ProhostAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Agent runs API, Agent runtime API, AI Employee DMs API, and 50 more. Tagged areas include Company, Property Management, Short-Term Rental, Vacation Rentals, and AI Agents.


  The ProhostAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ProhostAI''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: ProhostAI Plans Pricing
  plan_count: 9
  slug: prohostai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: ProhostAI Rate Limits
  slug: prohostai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ProhostAI API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 11
  slug: prohostai-rules
scopes:
- name: ProhostAI Scopes
  scope_count: 93
  slug: prohostai-scopes
  summary_line: 93 scopes
score:
  band: exemplar
  composite: 75.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 63.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.1
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 52
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: ProhostAI Authentication
  slug: prohostai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ProhostAI Domain Security
  slug: prohostai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProhostAI Vulnerability Disclosure
  slug: prohostai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: prohostai-create-and-cancel-reservation
  slug: prohostai-create-and-cancel-reservation
  url: https://artifacts.apis.io/prohostai/skills/prohostai-create-and-cancel-reservation.md
- name: prohostai-reply-to-guest
  slug: prohostai-reply-to-guest
  url: https://artifacts.apis.io/prohostai/skills/prohostai-reply-to-guest.md
- name: prohostai-subscribe-to-webhooks
  slug: prohostai-subscribe-to-webhooks
  url: https://artifacts.apis.io/prohostai/skills/prohostai-subscribe-to-webhooks.md
slug: prohostai
tags:
- Company
- Property Management
- Short-Term Rental
- Vacation Rentals
- AI Agents
- MCP
- Hospitality
- CRM
- Webhook
website: https://prohost.ai/
---
