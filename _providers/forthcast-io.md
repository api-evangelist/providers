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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol connector (stateless streamable HTTP, JSON-RPC 2.0 over POST) documented in the Forthcast llms.txt and listed in the official MCP Registry as io.forthcast/inventory. It o
  name: Forthcast Inventory MCP Connector
  slug: forthcast-inventory-mcp
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/forthcast-io/integrations/forthcast-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/forthcast-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/forthcast-io/plans/forthcast-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forthcast-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forthcast-io/conventions/forthcast-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forthcast-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/forthcast-io/security/forthcast-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/forthcast-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forthcast-io/authentication/forthcast-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forthcast-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/forthcast-io/scopes/forthcast-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/forthcast-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/forthcast-io/llms/forthcast-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forthcast-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/forthcast-io/well-known/forthcast-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forthcast-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/forthcast-io/hosts/forthcast-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/forthcast-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/forthcast-io/vendors/forthcast-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/forthcast-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/forthcast-io/security/forthcast-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forthcast-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forthcast-io/security/forthcast-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forthcast-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forthcast.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.forthcast.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.forthcast.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.forthcast.io/help
- group: operate
  title: ''
  type: Contact
  url: https://www.forthcast.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.forthcast.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.forthcast.io/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forthcast.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apps.shopify.com/forthcast
- group: start
  title: ''
  type: Login
  url: https://app.forthcast.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forthcast.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forthcast.io/privacy-policy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Reits0/forth-agent-skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forthcast/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://forthcast.io/llms.txt
created: '2026-12-25'
description: Forthcast is a demand forecasting and inventory planning app for Shopify stores, published by Forthsuite (founded 2025 in Amsterdam, the Netherlands). It produces store-wide demand forecasts and reorder points, smart reorder alerts and safety-stock planning, stockout and lost-sales tracking, and draft purchase orders that a merchant reviews before sending. Forthcast also runs a remote MCP connector at app.forthcast.io/mcp, listed in the official MCP Registry as io.forthcast/inventory, which offers public inventory planning calculators plus read-only Shopify store tools behind OAuth.
image: https://www.forthcast.io/static/images/forthcast-og.png
layout: provider
mcp_servers:
- description: ''
  name: Forthcast MCP Server
  slug: mcp
modified: '2026-12-25'
name: Forthcast
nav: Providers
network: true
overview: 'Forthcast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inventory, Demand Forecasting, Shopify, and E-Commerce.


  Forthcast''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Forthcast Plans Pricing
  plan_count: 1
  slug: forthcast-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Forthcast Rate Limits
  slug: forthcast-io-rate-limits
scopes:
- name: Forthcast Scopes
  scope_count: 1
  slug: forthcast-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.31
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Forthcast Authentication
  slug: forthcast-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Forthcast Domain Security
  slug: forthcast-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Forthcast Vulnerability Disclosure
  slug: forthcast-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: forthcast-io
tags:
- Company
- Inventory
- Demand Forecasting
- Shopify
- E-Commerce
- Purchase Orders
- MCP
website: https://forthcast.io/
---
