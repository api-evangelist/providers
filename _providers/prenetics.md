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
- description: Agent-native commerce surface for the IM8 Health (Prenetics) Shopify storefront, implemented with the Universal Commerce Protocol (UCP, 2026-04-08) over MCP. Agents discover capabilities at /.well-kno
  name: IM8 Health Agent Commerce (UCP / MCP)
  slug: im8-health-agent-commerce-ucp-mcp
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://prenetics.com
- group: other
  title: IM8 Health (flagship product)
  type: Portfolio
  url: https://im8health.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.prenetics.com/
- group: company
  title: ''
  type: Blog
  url: https://ir.prenetics.com/news-events/press-releases
- group: company
  title: ''
  type: Careers
  url: https://careers.prenetics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://im8health.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://im8health.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/prenetics/mcp/prenetics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prenetics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prenetics/well-known/prenetics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prenetics-well-known.yml
- group: agent
  href: https://artifacts.apis.io/prenetics/llms/prenetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prenetics-llms.txt
- group: design
  href: https://artifacts.apis.io/prenetics/conventions/prenetics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prenetics-conventions.yml
- group: design
  href: https://artifacts.apis.io/prenetics/conformance/prenetics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prenetics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/prenetics/security/prenetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prenetics-domain-security.yml
created: '2026-07-17'
description: 'Prenetics Global Limited (NASDAQ: PRE) is a consumer healthcare and longevity company whose flagship brand is IM8, a science-backed daily-nutrition and longevity supplement line co-founded with David Beckham that reached roughly $120M in annual recurring revenue within its first year. The company''s IM8 Health direct-to-consumer storefront runs on Shopify and exposes an agent-native commerce surface: it publishes an /llms.txt agent guide and a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp that advertises a hosted Model Context Protocol (MCP) shopping endpoint, letting AI agents search the catalog, build carts, and drive buyer-approved checkout via Shop Pay, Google Pay, and Shopify card handlers. Prenetics itself publishes no separate developer/API program; the agent-commerce surface is the IM8 Health UCP/MCP storefront.'
image: https://cdn.prod.website-files.com/635b81308992081d90756acb/69439a3fcfe67a98dae5dae7_android-chrome-512x512-256x256.png
layout: provider
mcp_servers:
- description: Remote MCP server at im8store.myshopify.com over HTTP; 5 tools listed.
  name: Prenetics MCP Server
  slug: im8-health-ucp-shopping
modified: '2026-07-20'
name: Prenetics
nav: Providers
network: true
overview: 'Prenetics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Health, Longevity, Nutrition, and Supplements.


  Prenetics'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prenetics/prenetics-2026-09-02T151934.png
security:
- kind: domain-security
  name: Prenetics Domain Security
  slug: prenetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prenetics
tags:
- Company
- Consumer Health
- Longevity
- Nutrition
- Supplements
- E-Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
website: https://prenetics.com
---
