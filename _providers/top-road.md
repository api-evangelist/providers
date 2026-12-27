---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets AI agents analyse and optimise a creator''s GPT Tools business (GPT monetisation, subscribers and usage analytics), offered on the Pro plan and above and '
  name: Top Road GPT Tools MCP Server
  slug: gpt-tools-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/top-road/plans/top-road-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/top-road-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/top-road/well-known/top-road-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/top-road-well-known.yml
- group: other
  href: https://artifacts.apis.io/top-road/hosts/top-road-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/top-road-hosts.yml
- group: build
  href: https://artifacts.apis.io/top-road/integrations/top-road-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/top-road-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/top-road/vendors/top-road-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/top-road-vendors.yml
- group: auth
  href: https://artifacts.apis.io/top-road/security/top-road-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/top-road-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toproad.ai
- group: company
  title: ''
  type: Blog
  url: https://toproad.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toproad.ai/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://toproad.ai/faq
- group: operate
  title: ''
  type: Support
  url: https://toproad.ai/contact
- group: start
  title: ''
  type: Login
  url: https://gpt-tools.co/app/login
- group: start
  title: ''
  type: Portal
  url: https://gpt-tools.co/app
- group: commercial
  title: ''
  type: Pricing
  url: https://toproad.ai/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://toproad.ai/blog/gettingstarted
created: '2026-12-24'
description: Top Road is a Y Combinator-backed company whose product, GPT Tools, is a third-party action that creators add to their custom GPTs in the OpenAI GPT Store to monetise them without coding. GPT Tools authenticates users by email verification, generates Stripe payment links inside the chat, checks payment status, puts a GPT behind a monthly subscription paywall with optional trials and discounts, whitelists paying customers, collects user emails as leads, and reports usage analytics, while Top Road handles billing, support, disputes and creator payouts via PayPal or Wise. The action's schema is supplied to builders inside the authenticated installation flow at gpt-tools.co; no public API reference or contract is published.
image: https://cdn.prod.website-files.com/67db7b681501865ec27099b6/687058e5d4921292d4ec9749_top%20road%20screenshot.png
layout: provider
mcp_servers:
- description: Remote MCP server for Top Road GPT Tools creators. The homepage Pro plan lists "Use AI agents to analyse and optimise your GPT business (via MCP)"; the endpoint is advertised as the protected resource
  name: Top Road GPT Tools MCP Server
  slug: top-road-gpt-tools-mcp-server
modified: '2026-12-24'
name: Top Road
nav: Providers
network: true
overview: 'Top Road is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, GPT Store, Monetization, and Payments.


  Top Road''s developer surface includes engineering blog, FAQ, support, developer portal, pricing, getting-started guide, and 9 more developer resources.'
plans:
- name: Top Road Plans Pricing
  plan_count: 3
  slug: top-road-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Top Road Authentication
  slug: top-road-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Top Road Domain Security
  slug: top-road-domain-security
  summary_line: TLSv1.3 · HSTS
slug: top-road
tags:
- Company
- Artificial Intelligence
- GPT Store
- Monetization
- Payments
- Subscription
- Analytics
- No-Code
website: https://toproad.ai
---
