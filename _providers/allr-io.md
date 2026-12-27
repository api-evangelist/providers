---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, unauthenticated, read-only remote MCP server (Streamable HTTP, stateless, JSON-RPC 2.0) exposing ALLR motorcycle-gear price data to AI assistants: catalog search with lowest landed cost per bu'
  name: ALLR MCP Server
  slug: allr-mcp-server
- description: 'GET or POST JSON endpoint behind the ALLR import duty calculator: takes destination, category, material, price, currency, and either a tracked store id or a seller country plus shipping figure, and re'
  name: ALLR Landed Cost Calculator API
  slug: allr-landed-cost-calculator-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/allr-io/rate-limits/allr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/allr-io/plans/allr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allr-io/conventions/allr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/allr-io/authentication/allr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allr-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/allr-io/lifecycle/allr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allr-io/errors/allr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allr-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/allr-io/llms/allr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allr-io-llms.txt
- group: other
  href: https://artifacts.apis.io/allr-io/hosts/allr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/allr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/allr-io/integrations/allr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/allr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/allr-io/vendors/allr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/allr-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://allr.io/
- group: auth
  href: https://artifacts.apis.io/allr-io/security/allr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allr-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://allr.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://allr.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://allr.io/contact
- group: company
  title: ''
  type: Blog
  url: https://allr.io/guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allr.io/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://allr.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://allr.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://allr.io/privacy
created: '2026-12-24'
description: ALLR (allr.io) is a motorcycle gear price-comparison engine operated by Some Company LTD of Ontario, Canada. It tracks helmets, jackets, suits, boots, gloves and protection across retailers and ranks offers by landed cost - item price plus shipping, import duty and customs brokerage, converted to the buyer's currency - for Canada, the US, the EU and the UK. It exposes its price data to AI assistants through a public, unauthenticated, read-only remote MCP server (Streamable HTTP) that searches the catalog, returns per-retailer landed-cost offer tables, lists price drops and recommends sizes, and documents a landed-cost calculator API.
image: https://allr.io/opengraph-image?e16be9517c1688fa
layout: provider
mcp_servers:
- description: Remote MCP server at allr.io; 5 tools listed.
  name: ALLR MCP Server
  slug: allr
modified: '2026-12-24'
name: ALLR
nav: Providers
network: true
overview: 'ALLR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Comparison, Motorcycle Gear, E-Commerce, and MCP.


  ALLR''s developer surface includes authentication, pricing, support, engineering blog, FAQ, and 16 more developer resources.'
plans:
- name: ALLR Plans Pricing
  plan_count: 2
  slug: allr-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: ALLR Rate Limits
  slug: allr-io-rate-limits
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 27.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ALLR Authentication
  slug: allr-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ALLR Domain Security
  slug: allr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allr-io
tags:
- Company
- Price Comparison
- Motorcycle Gear
- E-Commerce
- MCP
- Landed Cost
- Shopping
website: https://allr.io/
---
