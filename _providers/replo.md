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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 1
  name: Replo Agentic Access
  operation_count: 138
  slug: replo-agentic-access
  summary_line: 138 operations · 80 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that works on a person''s Replo account: build and publish sites, sell products, run forms and bookings, read analytics and research ads. It signs in with OAuth 2.1 '
  name: Replo MCP Server
  slug: replo-mcp-server
- description: Remote MCP server that searches the Replo documentation. It needs no sign-in.
  name: Replo Docs MCP
  slug: replo-docs-mcp
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Agent API from Replo, for agent.
  name: Replo Agent API
  slug: replo-agent-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Analytics API from Replo, for analytics.
  name: Replo Analytics API
  slug: replo-analytics-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Api-keys API from Replo, for api-keys.
  name: Replo API Keys API
  slug: replo-api-keys-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Assets API from Replo, for assets.
  name: Replo Assets API
  slug: replo-assets-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Booking-schedules API from Replo, for booking-schedules.
  name: Replo Booking Schedules API
  slug: replo-booking-schedules-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Booking-slots API from Replo, for booking-slots.
  name: Replo Booking Slots API
  slug: replo-booking-slots-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Booking-staff API from Replo, for booking-staff.
  name: Replo Booking Staff API
  slug: replo-booking-staff-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Bookings API from Replo, for bookings.
  name: Replo Bookings API
  slug: replo-bookings-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Brand API from Replo, for brand.
  name: Replo Brand API
  slug: replo-brand-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Comment-threads API from Replo, for comment-threads.
  name: Replo Comment Threads API
  slug: replo-comment-threads-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Custom-domains API from Replo, for custom-domains.
  name: Replo Custom Domains API
  slug: replo-custom-domains-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Domains API from Replo, for domains.
  name: Replo Domains API
  slug: replo-domains-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Event-types API from Replo, for event-types.
  name: Replo Event Types API
  slug: replo-event-types-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Feedback API from Replo, for feedback.
  name: Replo Feedback API
  slug: replo-feedback-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Files API from Replo, for files.
  name: Replo Files API
  slug: replo-files-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Form-contacts API from Replo, for form-contacts.
  name: Replo Form Contacts API
  slug: replo-form-contacts-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Form-responses API from Replo, for form-responses.
  name: Replo Form Responses API
  slug: replo-form-responses-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Forms API from Replo, for forms.
  name: Replo Forms API
  slug: replo-forms-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Fulfillments API from Replo, for fulfillments.
  name: Replo Fulfillments API
  slug: replo-fulfillments-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The InsightsReports API from Replo, for insightsreports.
  name: Replo Insights Reports API
  slug: replo-insightsreports-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Orders API from Replo, for orders.
  name: Replo Orders API
  slug: replo-orders-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Products API from Replo, for products.
  name: Replo Products API
  slug: replo-products-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Projects API from Replo, for projects.
  name: Replo Projects API
  slug: replo-projects-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Reviews API from Replo, for reviews.
  name: Replo Reviews API
  slug: replo-reviews-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shared-previews API from Replo, for shared-previews.
  name: Replo Shared Previews API
  slug: replo-shared-previews-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shipping-label-batches API from Replo, for shipping-label-batches.
  name: Replo Shipping Label Batches API
  slug: replo-shipping-label-batches-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shipping-labels API from Replo, for shipping-labels.
  name: Replo Shipping Labels API
  slug: replo-shipping-labels-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shipping-options API from Replo, for shipping-options.
  name: Replo Shipping Options API
  slug: replo-shipping-options-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shipping-packages API from Replo, for shipping-packages.
  name: Replo Shipping Packages API
  slug: replo-shipping-packages-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shipping-profiles API from Replo, for shipping-profiles.
  name: Replo Shipping Profiles API
  slug: replo-shipping-profiles-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Shipping-settings API from Replo, for shipping-settings.
  name: Replo Shipping Settings API
  slug: replo-shipping-settings-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Sites API from Replo, for sites.
  name: Replo Sites API
  slug: replo-sites-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Subscriptions API from Replo, for subscriptions.
  name: Replo Subscriptions API
  slug: replo-subscriptions-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Tasks API from Replo, for tasks.
  name: Replo Tasks API
  slug: replo-tasks-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Webhook-deliveries API from Replo, for webhook-deliveries.
  name: Replo Webhook Deliveries API
  slug: replo-webhook-deliveries-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Webhook-endpoints API from Replo, for webhook-endpoints.
  name: Replo Webhook Endpoints API
  slug: replo-webhook-endpoints-api
- baseURL: https://api.replo.app/v1
  baseurl_source: declared
  description: The Webhooks API from Replo, for webhooks.
  name: Replo Webhooks API
  slug: replo-webhooks-api
artifact_total: 59
asyncapis:
- description: ''
  name: Replo Webhooks
  slug: replo-webhooks
common:
- group: build
  href: https://artifacts.apis.io/replo/integrations/replo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/replo-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/replo/agentic-access/replo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replo-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/replo/plans/replo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/replo/rules/replo-rules.yml
  title: ''
  type: Spectral
  url: rules/replo-rules.yml
- group: design
  href: https://artifacts.apis.io/replo/json-ld/replo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/replo-context.jsonld
- group: design
  href: https://artifacts.apis.io/replo/vocabulary/replo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/replo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/replo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/replo/asyncapi/replo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/replo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/replo/data-model/replo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replo-data-model.yml
- group: build
  href: https://artifacts.apis.io/replo/cli/replo-cli.yml
  title: ''
  type: CLI
  url: cli/replo-cli.yml
- group: operate
  href: https://artifacts.apis.io/replo/changelog/replo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/replo-changelog.yml
- group: design
  href: https://artifacts.apis.io/replo/conventions/replo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/replo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/replo/scopes/replo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/replo-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.replo.app/api-reference/versioning
- group: design
  href: https://artifacts.apis.io/replo/lifecycle/replo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/replo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/replo/errors/replo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replo/conformance/replo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/replo/llms/replo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replo-llms.txt
- group: other
  href: https://artifacts.apis.io/replo/a2a/replo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/replo-a2a.yml
- group: build
  href: https://artifacts.apis.io/replo/mcp/replo-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/replo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/replo/mcp/replo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/replo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/replo/well-known/replo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replo-well-known.yml
- group: other
  href: https://artifacts.apis.io/replo/hosts/replo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/replo-hosts.yml
- group: other
  href: https://artifacts.apis.io/replo/vendors/replo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/replo-vendors.yml
- group: build
  href: https://artifacts.apis.io/replo/packages/replo-packages.yml
  title: ''
  type: SDKs
  url: packages/replo-packages.yml
- group: build
  href: https://artifacts.apis.io/replo/packages/replo-packages.yml
  title: ''
  type: Packages
  url: packages/replo-packages.yml
- group: auth
  href: https://artifacts.apis.io/replo/authentication/replo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/replo/security/replo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://replo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.replo.app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.replo.app/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.replo.app/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.replo.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.replo.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.replo.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.replo.app/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replo.app/
- group: operate
  title: ''
  type: Support
  url: https://support.replo.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replohq
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.replo.app/auth/signup
- group: other
  title: ''
  type: Feedback
  url: https://feedback.replo.app/
- group: build
  title: ''
  type: Integrations
  url: https://www.replo.app/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://www.replo.app/subprocessors.pdf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.replo.app/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.replo.app/api-reference/versioning
created: '2026-12-23'
description: 'Replo (Alchemy Technologies Incorporated, d/b/a Replo; Y Combinator-backed) is an AI site builder for commerce brands: it builds websites and landing pages from a link, an ad or an idea, sells products with checkout, runs forms and bookings, and measures what sells with A/B tests, heatmaps and analytics. Developers work with it through the versioned Replo Public API (bearer API keys, dated Replo-Api-Version header, signed webhooks), a remote MCP server at api.replo.app/v1/mcp with OAuth 2.1, agent skills, and the @replohq/sdk npm package that ships the replo CLI.'
image: https://assets.replocdn.com/brand/logos/square-app-icon-cream-on-black.svg
json_schemas:
- name: AgentSessionStatus
  property_count: 8
  slug: replo-agent-session-status
- name: Form
  property_count: 17
  slug: replo-form
- name: OrderEvent
  property_count: 10
  slug: replo-order-event
- name: Review
  property_count: 26
  slug: replo-review
- name: Subscription
  property_count: 19
  slug: replo-subscription
- name: SubscriptionSummary
  property_count: 18
  slug: replo-subscription-summary
jsonld:
- class_count: 42
  name: Replo Context
  property_count: 221
  slug: replo-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.replo.app requiring OAuth; 180 tools listed.
  name: Replo MCP Server
  slug: replo-mcp-server
modified: '2026-12-23'
name: Replo
nav: Providers
network: true
overview: 'Replo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Agent API, Analytics API, API Keys API, and 36 more. Tagged areas include Company, Website Builder, Landing Pages, E-Commerce, and Shopify.


  The Replo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Replo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: Replo Plans Pricing
  plan_count: 4
  slug: replo-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Replo Rate Limits
  slug: replo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Replo API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 8
  slug: replo-rules
scopes:
- name: Replo Scopes
  scope_count: 9
  slug: replo-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.84
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.3
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Replo Authentication
  slug: replo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Replo Domain Security
  slug: replo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: replo-fulfill-an-order
  slug: replo-fulfill-an-order
  url: https://artifacts.apis.io/replo/skills/replo-fulfill-an-order.md
- name: replo-manage-a-subscription
  slug: replo-manage-a-subscription
  url: https://artifacts.apis.io/replo/skills/replo-manage-a-subscription.md
- name: replo-publish-a-site
  slug: replo-publish-a-site
  url: https://artifacts.apis.io/replo/skills/replo-publish-a-site.md
- name: replo-receive-webhooks
  slug: replo-receive-webhooks
  url: https://artifacts.apis.io/replo/skills/replo-receive-webhooks.md
slug: replo
tags:
- Company
- Website Builder
- Landing Pages
- E-Commerce
- Shopify
- AI Agents
- MCP
- Analytics
- A/B Testing
- Webhook
website: https://replo.app/
---
