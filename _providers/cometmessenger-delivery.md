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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Comet Messenger Service Agentic Access
  operation_count: 4
  slug: cometmessenger-delivery-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://agents.cometmessenger.delivery
  baseurl_source: declared
  description: The Book API from Comet Messenger Service — 1 operation(s) for book.
  name: Comet Messenger Service Book API
  slug: cometmessenger-delivery-book-api
- baseURL: https://agents.cometmessenger.delivery
  baseurl_source: declared
  description: The Orders API from Comet Messenger Service — 1 operation(s) for orders.
  name: Comet Messenger Service Orders API
  slug: cometmessenger-delivery-orders-api
- baseURL: https://agents.cometmessenger.delivery
  baseurl_source: declared
  description: The Quote API from Comet Messenger Service — 1 operation(s) for quote.
  name: Comet Messenger Service Quote API
  slug: cometmessenger-delivery-quote-api
- baseURL: https://agents.cometmessenger.delivery
  baseurl_source: declared
  description: The Status API from Comet Messenger Service — 1 operation(s) for status.
  name: Comet Messenger Service Status API
  slug: cometmessenger-delivery-status-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/cometmessenger-delivery/agentic-access/cometmessenger-delivery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cometmessenger-delivery-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cometmessenger-delivery/plans/cometmessenger-delivery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cometmessenger-delivery-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cometmessenger-delivery/rules/cometmessenger-delivery-rules.yml
  title: ''
  type: Spectral
  url: rules/cometmessenger-delivery-rules.yml
- group: agent
  href: https://artifacts.apis.io/cometmessenger-delivery/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cometmessenger-delivery/conventions/cometmessenger-delivery-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cometmessenger-delivery-conventions.yml
- group: design
  href: https://artifacts.apis.io/cometmessenger-delivery/lifecycle/cometmessenger-delivery-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cometmessenger-delivery-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cometmessenger-delivery/conformance/cometmessenger-delivery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cometmessenger-delivery-conformance.yml
- group: other
  href: https://artifacts.apis.io/cometmessenger-delivery/overlays/cometmessenger-delivery-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cometmessenger-delivery-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cometmessenger-delivery/llms/cometmessenger-delivery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cometmessenger-delivery-llms.txt
- group: build
  href: https://artifacts.apis.io/cometmessenger-delivery/mcp/cometmessenger-delivery-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cometmessenger-delivery-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cometmessenger-delivery/mcp/cometmessenger-delivery-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cometmessenger-delivery-mcp.yml
- group: other
  href: https://artifacts.apis.io/cometmessenger-delivery/hosts/cometmessenger-delivery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cometmessenger-delivery-hosts.yml
- group: other
  href: https://artifacts.apis.io/cometmessenger-delivery/vendors/cometmessenger-delivery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cometmessenger-delivery-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.cometmessenger.delivery/
- group: docs
  title: ''
  type: APIReference
  url: https://cometmessenger.delivery/llms.txt
- group: auth
  href: https://artifacts.apis.io/cometmessenger-delivery/authentication/cometmessenger-delivery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cometmessenger-delivery-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cometmessenger-delivery/security/cometmessenger-delivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cometmessenger-delivery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cometmessenger.delivery/
- group: commercial
  title: ''
  type: Pricing
  url: https://cometmessenger.delivery/rate-sheet.html
- group: operate
  title: ''
  type: Support
  url: https://cometmessenger.delivery/comet-faqs.html
- group: start
  title: ''
  type: Login
  url: https://cometmessenger.delivery/login.html
- group: start
  title: ''
  type: SignUp
  url: https://cometmessenger.delivery/new-account.html
- group: start
  title: ''
  type: Portal
  url: https://cometmessenger.delivery/portal.html
- group: docs
  title: ''
  type: Documentation
  url: https://cometmessenger.delivery/docs/Comet_Brochure.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comet-messenger-service
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CometMessengerService
created: '2026-11-04'
description: Comet Messenger Service, Inc. is a Chicago same-day courier and delivery company operating since 1976, offering 24/7 dispatch, bike messengers in the Loop, car-to-truck delivery across Chicagoland, medical and legal couriers, TSA-certified airport delivery, court courtesy copies and concierge errands such as address checks and property watch. It runs an AI dispatcher named Haley and publishes an agent endpoint (agents.cometmessenger.delivery) advertising an MCP server and an OpenAPI description for quoting, booking and order status, with booking and orders gated by account keys.
image: https://cometmessenger.delivery/images/Comet_Chicago_Sky_hero.webp
layout: provider
mcp_servers:
- description: Remote MCP server at agents.cometmessenger.delivery over streamable HTTP requiring an API key; 4 tools listed.
  name: Comet Messenger Service MCP Server
  slug: comet-messenger
modified: '2026-11-04'
name: Comet Messenger Service
nav: Providers
network: true
overview: 'Comet Messenger Service publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Book API, Orders API, Quote API, and 1 more. Tagged areas include Company, Couriers, Same-Day Delivery, Logistics, and Chicago.


  The Comet Messenger Service catalog on APIs.io includes 1 Spectral governance ruleset.


  Comet Messenger Service''s developer surface includes engineering blog, API reference, authentication, pricing, support, signup flow, developer portal, and 19 more developer resources.'
plans:
- name: Comet Messenger Service Plans Pricing
  plan_count: 10
  slug: cometmessenger-delivery-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Comet Messenger Service Rate Limits
  slug: cometmessenger-delivery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Comet Messenger Service API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: cometmessenger-delivery-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 54.8
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Comet Messenger Service Authentication
  slug: cometmessenger-delivery-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Comet Messenger Service Domain Security
  slug: cometmessenger-delivery-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: quote-and-book-a-delivery
  slug: cometmessenger-delivery-quote-and-book-a-delivery
  url: https://artifacts.apis.io/cometmessenger-delivery/skills/cometmessenger-delivery-quote-and-book-a-delivery.md
- name: track-orders
  slug: cometmessenger-delivery-track-orders
  url: https://artifacts.apis.io/cometmessenger-delivery/skills/cometmessenger-delivery-track-orders.md
slug: cometmessenger-delivery
tags:
- Company
- Couriers
- Same-Day Delivery
- Logistics
- Chicago
- Delivery
- MCP
website: https://cometmessenger.delivery/
---
