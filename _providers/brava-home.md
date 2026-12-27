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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agentic-commerce surface for Brava's Shopify storefront. The store publishes a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp and a native Model Context Protocol (MCP) endpoint
  name: Brava Storefront Commerce (UCP / MCP)
  slug: brava-storefront-commerce-ucp-mcp
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.brava.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.brava.com
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.brava.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.brava.com/
- group: operate
  title: ''
  type: Support
  url: https://support.brava.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://shop.brava.com/account/register
- group: start
  title: ''
  type: Login
  url: https://shop.brava.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brava.com/welcome/TermsofService
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brava.com/welcome/Privacy
- group: agent
  href: https://artifacts.apis.io/brava-home/mcp/brava-home-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brava-home-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brava-home/well-known/brava-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brava-home-well-known.yml
- group: agent
  href: https://artifacts.apis.io/brava-home/llms/brava-home-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brava-home-llms.txt
- group: auth
  href: https://artifacts.apis.io/brava-home/security/brava-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brava-home-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brava-home/terms/brava-home-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brava-home-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brava-home/privacy/brava-home-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brava-home-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brava-home/eligibility/brava-home-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brava-home-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brava-home/ai-preferences/brava-home-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brava-home-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brava-home/data-license/brava-home-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brava-home-data-license.yml
created: '2026-07-17'
description: Brava Home, Inc. is a Redwood City, California consumer-hardware company that makes the Brava smart countertop oven — a connected cooking appliance that uses its patented Pure Light infrared-lamp technology to sear, bake, air-fry, dehydrate, toast, reheat, and slow-cook, controlled through the Brava Home mobile app and a guided recipe platform. Brava sells direct-to-consumer through a Shopify storefront at shop.brava.com. Brava does not publish a public developer/device API; its machine-facing surface is agentic commerce — the storefront exposes a Shopify-native Universal Commerce Protocol (UCP) profile at /.well-known/ucp and a Model Context Protocol (MCP) endpoint so shopping agents can search the catalog, build carts, and drive buyer-approved checkout. Originally added to the API Evangelist network as a cowboy-ventures portfolio lead, this profile has been enriched from Brava's real public surface.
image: https://shop.brava.com/cdn/shop/files/favicon180x180_180x180.png?v=1622467377
layout: provider
mcp_servers:
- description: Brava's storefront (shop.brava.com) is a Shopify store that exposes a native Model Context Protocol (MCP) endpoint via the Universal Commerce Protocol (UCP, https://ucp.dev). Agents call MCP tools/lis
  name: Brava Home MCP Server
  slug: brava-shopping
modified: '2026-10-06'
name: Brava Home
nav: Providers
network: true
overview: 'Brava Home is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Smart Home, Kitchen, and Cooking.


  Brava Home''s developer surface includes pricing, engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brava-home/brava-home-2026-08-07T162746.png
security:
- kind: domain-security
  name: Brava Home Domain Security
  slug: brava-home-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: brava-home
tags:
- Company
- Consumer
- Smart Home
- Kitchen
- Cooking
- Appliances
- Connected Devices
- IoT
- E-Commerce
- Agentic Commerce
website: https://www.brava.com
---
