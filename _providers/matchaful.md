---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The store's Shopify-provided Universal Commerce Protocol agent-commerce surface — a live MCP shopping endpoint (search_catalog, create_cart, create_checkout, update_checkout, complete_checkout) docume
  name: Matchaful Agent Commerce (UCP)
  slug: matchaful-agent-commerce-ucp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/matchaful/security/matchaful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchaful-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchaful.com/
- group: company
  title: ''
  type: Blog
  url: https://www.matchaful.com/blogs/the-matchaful-blog
- group: start
  title: ''
  type: SignUp
  url: https://www.matchaful.com/account/register
- group: operate
  title: ''
  type: Support
  url: https://www.matchaful.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matchaful.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matchaful.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/matchaful/well-known/matchaful-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matchaful-well-known.yml
- group: agent
  href: https://artifacts.apis.io/matchaful/llms/matchaful-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchaful-llms.txt
- group: agent
  href: https://artifacts.apis.io/matchaful/mcp/matchaful-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matchaful-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matchaful/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/matchaful/terms/matchaful-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matchaful-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matchaful/privacy/matchaful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matchaful-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matchaful/eligibility/matchaful-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matchaful-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/matchaful/ai-preferences/matchaful-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/matchaful-ai-preferences.yml
created: '2026-07-17'
description: 'Matchaful is a premium Japanese matcha brand selling single-origin, organically-grown ceremonial matcha from Shizuoka, Japan — ground to order, pesticide-free, and third-party tested under its Farm-to-Whisk program. It sells direct-to-consumer through a Shopify storefront and runs physical cafes, and is a Techstars portfolio company. Matchaful publishes no traditional developer REST API or OpenAPI, but its Shopify storefront exposes a live agent-commerce surface: an /llms.txt and /agents.md agent instruction set, a Universal Commerce Protocol (UCP, ucp.dev) merchant profile at /.well-known/ucp, a first-party MCP shopping endpoint at /api/ucp/mcp, and Shopify Customer Account OIDC/OAuth discovery documents served under the store domain.'
image: https://www.matchaful.com/cdn/shop/files/matchaful-organic-matcha-website-hero.jpg?v=1780489902
layout: provider
mcp_servers:
- description: Remote MCP server at www.matchaful.com over HTTP; 5 tools listed.
  name: Matchaful MCP Server
  slug: matchaful-ucp-shopping
modified: '2026-07-20'
name: Matchaful
nav: Providers
network: true
overview: 'Matchaful is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Matcha, Tea, Food and Beverage, and Consumer Packaged Goods.


  Matchaful''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matchaful/matchaful-2026-08-07T172128.png
security:
- kind: domain-security
  name: Matchaful Domain Security
  slug: matchaful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matchaful
tags:
- Company
- Matcha
- Tea
- Food and Beverage
- Consumer Packaged Goods
- E-Commerce
- Direct to Consumer
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
website: https://matchaful.com/
---
