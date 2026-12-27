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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 41.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote Model Context Protocol server that lets Claude, ChatGPT and Gemini manage an Orderli account: read and edit menus and translations, check POS connectivity and inspect what was sent to the POS, '
  name: Orderli MCP Server
  slug: orderli-mcp-server
- description: 'Outbound integration for an in-house POS or ERP: Orderli posts every order as JSON to a URL the customer chooses, with the customer''s own product and option ids, and can request the menu, fetch a tabl'
  name: Orderli Webhook API
  slug: orderli-webhook-api
- description: Beta API with scoped-permission API tokens that lets a customer system fetch Orderli data itself and hand over to the checkout. Keys and documentation are issued per customer; no public reference or b
  name: Orderli API
  slug: orderli-api
artifact_total: 10
asyncapis:
- description: ''
  name: Orderli Webhooks
  slug: orderli-webhooks
common:
- group: build
  href: https://artifacts.apis.io/orderli/integrations/orderli-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orderli-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/orderli/plans/orderli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orderli-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orderli/asyncapi/orderli-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orderli-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/orderli/authentication/orderli-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orderli-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orderli/scopes/orderli-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orderli-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orderli.com
- group: design
  href: https://artifacts.apis.io/orderli/lifecycle/orderli-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orderli-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/orderli/llms/orderli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orderli-llms.txt
- group: agent
  href: https://artifacts.apis.io/orderli/mcp/orderli-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orderli-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orderli/well-known/orderli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orderli-well-known.yml
- group: other
  href: https://artifacts.apis.io/orderli/hosts/orderli-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orderli-hosts.yml
- group: other
  href: https://artifacts.apis.io/orderli/vendors/orderli-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orderli-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orderli/security/orderli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orderli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orderli.com/en
- group: company
  title: ''
  type: Blog
  url: https://blog.orderli.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://orderli.com/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orderli.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orderli.com/en/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://orderli.com/en/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.orderli.com/
- group: start
  title: ''
  type: Login
  url: https://admin.orderli.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.orderli.com/docs
- group: company
  title: ''
  type: About
  url: https://orderli.com/en/about
- group: operate
  title: ''
  type: Contact
  url: https://orderli.com/en/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://orderli.com/en/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://orderli.com/en/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://orderli.com/en/privacy-policy
created: '2026-12-23'
description: 'Orderli B.V. (Rotterdam, founded 2020, backed by Y Combinator) makes ordering and payment software for hospitality in the Netherlands, Belgium and Germany: guests order and pay by QR code at the table, at a self-service kiosk or in the venue''s own takeaway and delivery shop, and orders route to the right station or straight into the venue''s POS. Developers and agents reach it through a remote OAuth-protected MCP server listed in the Claude and ChatGPT directories, an outbound Webhook API that pushes orders as JSON to a customer system, and a beta Orderli API whose keys and documentation are issued per customer.'
image: https://orderli.com/images/branding/orderli-logo-oranje.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.orderli.com over streamable HTTP requiring OAuth; 18 tools listed.
  name: Orderli
  slug: orderli
modified: '2026-12-23'
name: Orderli
nav: Providers
network: true
overview: 'Orderli is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Restaurant, QR Ordering, and Payments.


  The Orderli catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Orderli''s developer surface includes authentication, engineering blog, pricing, support, documentation, and 22 more developer resources.'
plans:
- name: Orderli Plans Pricing
  plan_count: 4
  slug: orderli-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Orderli Rate Limits
  slug: orderli-rate-limits
scopes:
- name: Orderli Scopes
  scope_count: 2
  slug: orderli-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 19.5
      score: 31.5
      weight: 0.15
    base: 37.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 21.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orderli Authentication
  slug: orderli-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Orderli Domain Security
  slug: orderli-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orderli
tags:
- Company
- Hospitality
- Restaurant
- QR Ordering
- Payments
- Point-of-Sale
- MCP
- Webhook
website: https://orderli.com/en
---
