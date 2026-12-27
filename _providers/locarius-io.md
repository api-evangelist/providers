---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no authentication) that lets AI agents find upcoming live events on Locarius, read event details and purchasable ticket types with all-in prices,
  name: Locarius Tickets MCP Server
  slug: locarius-tickets-mcp-server
artifact_total: 8
asyncapis:
- description: ''
  name: Locarius Io Order Webhooks
  slug: locarius-io-order-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/locarius-io/plans/locarius-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locarius-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/locarius-io/asyncapi/locarius-io-order-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/locarius-io-order-webhooks.yml
- group: design
  href: https://artifacts.apis.io/locarius-io/components/locarius-io-components.yml
  title: ''
  type: Components
  url: components/locarius-io-components.yml
- group: design
  href: https://artifacts.apis.io/locarius-io/conventions/locarius-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/locarius-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/locarius-io/authentication/locarius-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/locarius-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/locarius-io/llms/locarius-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locarius-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/locarius-io/mcp/locarius-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/locarius-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/locarius-io/well-known/locarius-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/locarius-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/locarius-io/hosts/locarius-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/locarius-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/locarius-io/integrations/locarius-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/locarius-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/locarius-io/security/locarius-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locarius-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locarius.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://locarius.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://locarius.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locarius.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://locarius.io/tos
- group: company
  title: ''
  type: About
  url: https://locarius.io/about
- group: other
  title: ''
  type: Features
  url: https://locarius.io/features
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Three-Hippies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/locarius-tickets
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/locarius.io
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=100090025791780
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://locarius.io/privacy
created: '2026-12-25'
description: Locarius is a Canadian ticketing platform, made in Prince Edward Island, for live events -- concerts, theatre, comedy, festivals, sports and community events. Organizers sell tickets on Locarius and buyers receive them by email and in the Locarius mobile apps. For AI agents it runs a public, unauthenticated remote MCP server (registry name io.locarius/tickets) that searches events, returns event and ticket-type details with all-in prices, and starts a checkout whose payment link the buyer completes. Organizers can also receive HMAC-signed order.completed webhooks.
image: https://locarius.io/assets/images/locarius/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.prod.locarius.io over streamable HTTP; 3 tools listed.
  name: Locarius Tickets MCP Server
  slug: locarius
- description: ''
  name: Locarius Tickets MCP Server
  slug: server-card-json
modified: '2026-12-25'
name: Locarius Tickets
nav: Providers
network: true
overview: 'Locarius Tickets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Live Events, and MCP.


  The Locarius Tickets catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Locarius Tickets'' developer surface includes authentication, pricing, support, and 20 more developer resources.'
plans:
- name: Locarius Tickets Plans Pricing
  plan_count: 2
  slug: locarius-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Locarius Tickets Rate Limits
  slug: locarius-io-rate-limits
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 32.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Locarius Tickets Authentication
  slug: locarius-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Locarius Tickets Domain Security
  slug: locarius-io-domain-security
  summary_line: TLSv1.2 · DMARC
slug: locarius-io
tags:
- Company
- Ticketing
- Event
- Live Events
- MCP
- Webhook
- Canada
website: https://locarius.io/
---
