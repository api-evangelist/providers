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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 22.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The agent-native commerce surface of the IM8 Health Shopify storefront: a Universal Commerce Protocol (UCP) merchant profile with a hosted MCP shopping endpoint (catalog search, cart, checkout, fulfil'
  name: IM8 Health Agent Commerce Surface
  slug: im8-health-agent-commerce-surface
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/im8/security/im8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/im8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://im8health.com
- group: docs
  title: ''
  type: Documentation
  url: https://im8health.com/agents.md
- group: agent
  href: https://artifacts.apis.io/im8/mcp/im8-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/im8-mcp.yml
- group: auth
  href: https://artifacts.apis.io/im8/authentication/im8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/im8-authentication.yml
- group: auth
  href: https://artifacts.apis.io/im8/scopes/im8-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/im8-scopes.yml
- group: agent
  href: https://artifacts.apis.io/im8/well-known/im8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/im8-well-known.yml
- group: agent
  href: https://artifacts.apis.io/im8/llms/im8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/im8-llms.txt
- group: design
  href: https://artifacts.apis.io/im8/conformance/im8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/im8-conformance.yml
- group: company
  title: ''
  type: Blog
  url: https://im8health.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://im8health.com/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://im8health.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://im8health.com/policies/terms-of-service
created: '2026-07-17'
description: 'IM8 Health is a health and wellness company whose flagship product, IM8 Daily Ultimate Essentials, is a clinically studied, third-party tested all-in-one daily supplement combining 90 nutrient-rich ingredients — vitamins, minerals, probiotics, prebiotics, adaptogens and superfoods — into a single drink that replaces roughly 16 capsules. Co-founded by David Beckham and guided by a named scientific advisory board, IM8 sells direct-to-consumer through its Shopify-powered online store at im8health.com. That storefront exposes a modern agent-native commerce surface: a Universal Commerce Protocol (UCP) merchant profile, a hosted Model Context Protocol (MCP) shopping endpoint, an llms.txt / agents.md guide for AI shopping assistants, and Shopify Customer Account OAuth 2.0 / OpenID Connect authentication (including customer-account-mcp-api scopes). IM8 is a General Catalyst portfolio company added to the API Evangelist network and enriched from its public agent-commerce surface.'
image: https://im8health.com/cdn/shop/files/im8-meta-image_1_-min.jpg
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol (MCP) shopping endpoint exposed by the IM8 Health Shopify storefront via the Universal Commerce Protocol (UCP). Discovered from the store's /.well-known/ucp merchant prof
  name: IM8 Health UCP Shopping MCP
  slug: im8-health-ucp-shopping-mcp
modified: '2026-07-19'
name: IM8 Health
nav: Providers
network: true
overview: 'IM8 Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Supplements, and Nutrition.


  IM8 Health''s developer surface includes documentation, authentication, engineering blog, and 10 more developer resources.'
random_paper: 30
scopes:
- name: IM8 Health Scopes
  scope_count: 4
  slug: im8-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/im8/im8-2026-08-07T170629.png
security:
- kind: authentication
  name: IM8 Health Authentication
  slug: im8-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: IM8 Health Domain Security
  slug: im8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: im8
tags:
- Company
- Health
- Wellness
- Supplements
- Nutrition
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- Shopify
- Universal Commerce Protocol
- MCP
website: https://im8health.com
---
