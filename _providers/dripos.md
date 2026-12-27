---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only remote MCP connector for Claude and ChatGPT that reports on a Dripos company's sales, products, modifiers and labor (List Locations, Get Sales Summary, Get Product Sales, Get Modifier Sales,
  name: Dripos MCP Server
  slug: dripos-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/dripos/rate-limits/dripos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dripos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dripos/plans/dripos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dripos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dripos/changelog/dripos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dripos-changelog.yml
- group: design
  href: https://artifacts.apis.io/dripos/conventions/dripos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dripos-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dripos/authentication/dripos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dripos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dripos/scopes/dripos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dripos-scopes.yml
- group: design
  href: https://artifacts.apis.io/dripos/lifecycle/dripos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dripos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dripos/conformance/dripos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dripos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dripos/llms/dripos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dripos-llms.txt
- group: other
  href: https://artifacts.apis.io/dripos/a2a/dripos-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dripos-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dripos/mcp/dripos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dripos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dripos/well-known/dripos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dripos-well-known.yml
- group: other
  href: https://artifacts.apis.io/dripos/hosts/dripos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dripos-hosts.yml
- group: build
  href: https://artifacts.apis.io/dripos/integrations/dripos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dripos-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dripos/vendors/dripos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dripos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dripos/security/dripos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dripos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dripos.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dripos.com/getstarted
- group: start
  title: ''
  type: SignUp
  url: https://www.dripos.com/getstarted
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dripos.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.dripos.com/welcome/home
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.dripos.com/updates/product-updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dripos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dripos.com/counter-talk
- group: start
  title: ''
  type: Login
  url: https://dashboard.dripos.com/
- group: company
  title: ''
  type: About
  url: https://www.dripos.com/about-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.dripos.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dripos.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dripos.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dripos/
created: '2026-12-15'
description: Dripos is a New York-based, Y Combinator-backed company that builds an all-in-one point of sale and operating system for independent coffee shops. Its platform combines POS, online and mobile app ordering, branded apps, a menu builder, kitchen display system, team management, marketing tools, operations and earnings management, and supported hardware, run through a web dashboard with iOS and Android apps.
image: https://cdn.prod.website-files.com/694c56bbbf991cbb082f7438/6978bda02ef9fd786b3e6e48_dripos-og.jpg
layout: provider
mcp_servers:
- description: Read-only remote MCP connector for Claude and ChatGPT that reports on a Dripos company's sales, products, modifiers and labor, plus a search over the Dripos support guidebook. Not yet listed in the Cl
  name: Dripos MCP Server
  slug: dripos
modified: '2026-12-15'
name: Dripos
nav: Providers
network: true
overview: 'Dripos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Coffee Shops, Restaurant, and Online Ordering.


  Dripos'' developer surface includes changelog, authentication, getting-started guide, signup flow, pricing, support, engineering blog, and 23 more developer resources.'
plans:
- name: Dripos Plans Pricing
  plan_count: 9
  slug: dripos-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Dripos Rate Limits
  slug: dripos-rate-limits
scopes:
- name: Dripos Scopes
  scope_count: 2
  slug: dripos-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 19.5
      score: 27.1
      weight: 0.15
    base: 36.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.9
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dripos Authentication
  slug: dripos-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dripos Domain Security
  slug: dripos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dripos
tags:
- Company
- Point-of-Sale
- Coffee Shops
- Restaurant
- Online Ordering
- Kitchen Display System
- Hospitality
- Payments
website: https://dripos.com
---
