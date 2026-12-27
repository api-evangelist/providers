---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 44.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A live remote Model Context Protocol server implementing the Universal Commerce Protocol dev.ucp.shopping service for the Supergoop! store. An anonymous tools/list returns 13 tools with full JSON Sche
  name: Supergoop! UCP Shopping MCP Server
  slug: supergoop-ucp-shopping-mcp-server
- description: 'The Shopify Storefront GraphQL API as served for supergoop.com. Introspection is open and anonymous, returning 428 types, 34 root query fields and 41 mutations covering products, collections, search, '
  name: Supergoop! Storefront GraphQL API
  slug: supergoop-storefront-graphql-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/supergoop/lifecycle/supergoop-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/supergoop-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/supergoop/hosts/supergoop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supergoop-hosts.yml
- group: other
  href: https://artifacts.apis.io/supergoop/vendors/supergoop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supergoop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/supergoop/security/supergoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supergoop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supergoop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://supergoop.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://supergoop.com/pages/faq-help
- group: start
  title: ''
  type: SignUp
  url: https://supergoop.com/account/register
- group: start
  title: ''
  type: Login
  url: https://supergoop.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supergoop.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supergoop.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supergoop
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/supergoop-stock
- group: agent
  href: https://artifacts.apis.io/supergoop/llms/supergoop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supergoop-llms.txt
- group: agent
  href: https://artifacts.apis.io/supergoop/well-known/supergoop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supergoop-well-known.yml
- group: auth
  href: https://artifacts.apis.io/supergoop/authentication/supergoop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supergoop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/supergoop/scopes/supergoop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/supergoop-scopes.yml
- group: design
  href: https://artifacts.apis.io/supergoop/errors/supergoop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supergoop-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/supergoop/rate-limits/supergoop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supergoop-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/supergoop/mcp/supergoop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supergoop-mcp.yml
- group: build
  href: https://artifacts.apis.io/supergoop/mcp/supergoop-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/supergoop-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/supergoop/conventions/supergoop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supergoop-conventions.yml
- group: design
  href: https://artifacts.apis.io/supergoop/conventions/supergoop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/supergoop-conventions.yml
- group: design
  href: https://artifacts.apis.io/supergoop/lifecycle/supergoop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supergoop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/supergoop/conformance/supergoop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supergoop-conformance.yml
- group: design
  href: https://artifacts.apis.io/supergoop/data-model/supergoop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supergoop-data-model.yml
- group: agent
  href: https://artifacts.apis.io/supergoop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/supergoop/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: commercial
  href: https://artifacts.apis.io/supergoop/plans/supergoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supergoop-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/supergoop/terms/supergoop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supergoop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supergoop/privacy/supergoop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supergoop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supergoop/eligibility/supergoop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supergoop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/supergoop/ai-preferences/supergoop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/supergoop-ai-preferences.yml
created: '2026-08-29'
description: 'Supergoop! is a prestige suncare brand founded in 2005 by Holly Thaggard and headquartered in San Antonio, Texas, selling SPF-first skincare, body, makeup and kids products direct-to-consumer at supergoop.com and through retail partners; Blackstone Growth took a majority stake in 2021 at a reported $600-700 million valuation. It is not a software company and runs no developer program, but its Shopify storefront exposes three live, anonymous machine surfaces on its own domain: a Universal Commerce Protocol (UCP) shopping MCP server at /api/ucp/mcp with 13 tools, a fully introspectable Storefront GraphQL API at /api/2026-07/graphql.json with 428 types, and agent-facing instructions at /agents.md and /llms.txt that publish the discovery paths, the six-step agent purchase flow and a hard human-approval rule on payment.'
examples:
- key_count: 1
  name: Supergoop! Products Json Response
  slug: supergoop-products-json-response
- key_count: 2
  name: Supergoop! Storefront Graphql Products Response
  slug: supergoop-storefront-graphql-products-response
- key_count: 3
  name: Supergoop! Ucp Mcp Error Authentication Required
  slug: supergoop-ucp-mcp-error-authentication-required
- key_count: 3
  name: Supergoop! Ucp Mcp Error Profile Unreachable
  slug: supergoop-ucp-mcp-error-profile-unreachable
image: https://supergoop.com/cdn/shop/files/logo_desktop.svg
layout: provider
mcp_servers:
- description: Supergoop! serves a live, remote Model Context Protocol server at https://supergoop.com/api/ucp/mcp implementing the Universal Commerce Protocol (UCP) shopping service. An anonymous tools/list POST re
  name: Supergoop! UCP Shopping MCP Server
  slug: supergoop-ucp-shopping-mcp-server
modified: '2026-08-29'
name: Supergoop!
nav: Providers
network: true
overview: 'Supergoop! is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sunscreen, Skincare, Beauty, and Cosmetics.


  Supergoop!''s developer surface includes documentation, support, signup flow, authentication, code examples, and 28 more developer resources.'
plans:
- name: Supergoop! Plans Pricing
  plan_count: 0
  slug: supergoop-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Supergoop! Rate Limits
  slug: supergoop-rate-limits
scopes:
- name: Supergoop! Scopes
  scope_count: 4
  slug: supergoop-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 37.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 51.1
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supergoop/supergoop-2026-09-02T161239.png
security:
- kind: authentication
  name: Supergoop! Authentication
  slug: supergoop-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Supergoop! Domain Security
  slug: supergoop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: supergoop-agent-checkout
  slug: supergoop-agent-checkout
  url: https://artifacts.apis.io/supergoop/skills/supergoop-agent-checkout.md
- name: supergoop-find-sunscreen
  slug: supergoop-find-sunscreen
  url: https://artifacts.apis.io/supergoop/skills/supergoop-find-sunscreen.md
slug: supergoop
tags:
- Company
- Sunscreen
- Skincare
- Beauty
- Cosmetics
- Consumer Goods
- Retail
- E-Commerce
- Direct to Consumer
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- GraphQL
website: https://supergoop.com/
---
