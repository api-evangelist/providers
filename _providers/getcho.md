---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: A last mile and same-day delivery API that quotes, books and tracks deliveries across local and national delivery partners (including Uber, DoorDash, Grubhub, Roadie and Frayt) through one integration
  name: Getcho Last Mile Delivery API
  slug: last-mile-delivery-api
- description: Remote MCP server advertised by the OAuth protected-resource metadata at https://api.getcho.app/.well-known/oauth-protected-resource (resource https://api.getcho.app/mcp, scope business_orders, author
  name: Getcho MCP Server
  slug: mcp-server
- description: Endpoint documented in https://getcho.app/llms.txt for AI assistants acting for a user, with permission, to submit a delivery quote request (POST /api/v1/landing-page/quote-request with website plus p
  name: Getcho Quote Request API
  slug: quote-request-api
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/getcho/integrations/getcho-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getcho-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getcho/plans/getcho-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcho-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getcho/conventions/getcho-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getcho-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getcho/authentication/getcho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getcho-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getcho/scopes/getcho-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getcho-scopes.yml
- group: design
  href: https://artifacts.apis.io/getcho/conformance/getcho-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcho-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getcho/llms/getcho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcho-llms.txt
- group: agent
  href: https://artifacts.apis.io/getcho/well-known/getcho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcho-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcho/hosts/getcho-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcho-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcho/vendors/getcho-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcho-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getcho/security/getcho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcho-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcho.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://getcho.app/pricing/
- group: operate
  title: ''
  type: Support
  url: https://getcho.app/support/
- group: company
  title: ''
  type: Blog
  url: https://getcho.app/blogs/
- group: docs
  title: ''
  type: Guides
  url: https://getcho.app/guides/
- group: build
  title: ''
  type: Integrations
  url: https://getcho.app/integrations/
- group: other
  title: ''
  type: APIOverview
  url: https://getcho.app/services/last-mile-delivery-api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcho.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcho.app/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcho
created: '2026-12-16'
description: Getcho is a New York-based, Y Combinator-backed delivery operations platform (founded 2021) that runs same day delivery, local distribution and shipping for stores, brands and 3PLs, routing each order to the right fleet. It offers ship-from-store, same-day delivery at checkout, inventory transfers between locations, multi-stop and recurring deliveries, branded tracking and a single dispatch dashboard across fleets, with integrations for Shopify, WooCommerce, Packiyo, Warehance, CleanCloud and Slack, and a last-mile delivery API with webhooks that send every delivery status change back to the customer's system.
image: https://getcho.app/images/og/og-share.jpg
layout: provider
mcp_servers:
- description: ''
  name: Getcho MCP Server
  slug: mcp
modified: '2026-12-16'
name: Getcho
nav: Providers
network: true
overview: 'Getcho is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Last Mile Delivery, Logistics, and Same-Day Delivery.


  Getcho''s developer surface includes authentication, pricing, support, engineering blog, and 17 more developer resources.'
plans:
- name: Getcho Plans Pricing
  plan_count: 3
  slug: getcho-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Getcho Rate Limits
  slug: getcho-rate-limits
scopes:
- name: Getcho Scopes
  scope_count: 1
  slug: getcho-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.8
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 0.0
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
  previous_composite: 19.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Getcho Authentication
  slug: getcho-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Getcho Domain Security
  slug: getcho-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getcho
tags:
- Company
- Delivery
- Last Mile Delivery
- Logistics
- Same-Day Delivery
- Shipping
- E-Commerce
- Dispatch
website: https://getcho.app/
---
