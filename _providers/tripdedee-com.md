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
  dimensions:
    agent_card: conformant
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted remote MCP server (Streamable HTTP) for searching local Thai restaurants, shops, hotels, people to hire and job posts, quoting real delivery totals and returning web order links anonymously; th
  name: TripDeDee MCP Server
  slug: tripdedee-mcp-server
- description: Agent2Agent 1.0 JSON-RPC agent for finding shops near a location, checking delivery coverage, menus, honest-price badges and reviews, hotels and room availability, people to hire and job posts, with a
  name: TripDeDee A2A Agent
  slug: tripdedee-a2a-agent
artifact_total: 8
common:
- group: operate
  title: ''
  type: Support
  url: https://help.tripdedee.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tripdedee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.tripdedee.com/
- group: operate
  href: https://artifacts.apis.io/tripdedee-com/rate-limits/tripdedee-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tripdedee-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tripdedee-com/plans/tripdedee-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripdedee-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tripdedee-com/conventions/tripdedee-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tripdedee-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tripdedee-com/authentication/tripdedee-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tripdedee-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tripdedee-com/scopes/tripdedee-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tripdedee-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/tripdedee-com/conformance/tripdedee-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tripdedee-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tripdedee-com/llms/tripdedee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tripdedee-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tripdedee-com/a2a/tripdedee-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tripdedee-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tripdedee-com/well-known/tripdedee-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tripdedee-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tripdedee-com/hosts/tripdedee-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tripdedee-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/tripdedee-com/integrations/tripdedee-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tripdedee-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tripdedee-com/vendors/tripdedee-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tripdedee-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tripdedee-com/security/tripdedee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripdedee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tripdedee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tripdedee.com/ai
- group: commercial
  title: ''
  type: Pricing
  url: https://tripdedee.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tripdedee.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tripdedee.com/legal/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tripdedee.com/legal/terms-of-service.html
- group: start
  title: ''
  type: SignUp
  url: https://tripdedee.com/download
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tripdedee.com/legal/privacy-policy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://tripdedee.com/legal/privacy-policy.html
- group: other
  title: ''
  type: DataResidency
  url: https://tripdedee.com/legal/privacy-policy.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://tripdedee.com/privacy
created: '2026-12-24'
description: 'TripDeDee (ทริปดีดี) is a Thai local-commerce platform operated by Tripdedee-Thee Co., Ltd. (Samut Prakan, Thailand): food delivery from local restaurants at shop-front prices with rider delivery and cash on delivery, nationwide shopping from local shops, hotels and homestays, and a marketplace for riders, local guides, job posts and errands. Its agent surface is a hosted remote MCP server (anonymous search tools plus an OAuth 2.1 sign-in-with-LINE endpoint for ordering) and an A2A 1.0 agent card, with per-shop agent cards and an llms.txt index; merchants subscribe to POS and storefront packages in the app.'
image: https://tripdedee.com/logo.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at tripdedee.com over streamable HTTP requiring OAuth; 34 tools listed.
  name: TripDeDee MCP Server
  slug: tripdedee
modified: '2026-12-24'
name: TripDeDee
nav: Providers
network: true
overview: 'TripDeDee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Thailand, Local Commerce, and MCP.


  TripDeDee''s developer surface includes support, authentication, documentation, pricing, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: TripDeDee Plans Pricing
  plan_count: 4
  slug: tripdedee-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: TripDeDee Rate Limits
  slug: tripdedee-com-rate-limits
scopes:
- name: TripDeDee Scopes
  scope_count: 3
  slug: tripdedee-com-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.65
      facet: regulatory
      mean: 15.1
      score: 46.1
      weight: 0.15
    base: 35.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TripDeDee Authentication
  slug: tripdedee-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TripDeDee Domain Security
  slug: tripdedee-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tripdedee-com
tags:
- Company
- Food Delivery
- Thailand
- Local Commerce
- MCP
- A2A
- Hotels
- Marketplace
- AI Agents
website: https://tripdedee.com/
---
