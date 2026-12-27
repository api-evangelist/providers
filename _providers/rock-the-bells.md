---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'A live, remote Model Context Protocol server on Rock The Bells'' own storefront host implementing the Universal Commerce Protocol shopping service. Thirteen tools let an agent search the catalog, look '
  name: Rock The Bells Commerce MCP Server (UCP)
  slug: rock-the-bells-commerce-mcp
- description: The Shopify Storefront GraphQL API as served on Rock The Bells' own domain. Full introspection succeeded anonymously on 2026-08-26, returning a 414-type schema with 34 root query fields and 41 mutatio
  name: Rock The Bells Storefront GraphQL API
  slug: rock-the-bells-storefront-graphql
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://shop.rockthebells.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.rockthebells.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/rock-the-bells/llms/rock-the-bells-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rock-the-bells-llms.txt
- group: agent
  href: https://artifacts.apis.io/rock-the-bells/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rock-the-bells/mcp/rock-the-bells-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rock-the-bells-mcp.yml
- group: build
  href: https://artifacts.apis.io/rock-the-bells/mcp/rock-the-bells-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rock-the-bells-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rock-the-bells/well-known/rock-the-bells-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rock-the-bells-well-known.yml
- group: docs
  href: https://artifacts.apis.io/rock-the-bells/graphql/rock-the-bells-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/rock-the-bells-storefront.graphql
- group: docs
  href: https://artifacts.apis.io/rock-the-bells/json-schema/rock-the-bells-ucp-tool-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/rock-the-bells-ucp-tool-schemas.json
- group: design
  href: https://artifacts.apis.io/rock-the-bells/conventions/rock-the-bells-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rock-the-bells-conventions.yml
- group: design
  href: https://artifacts.apis.io/rock-the-bells/conventions/rock-the-bells-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rock-the-bells-conventions.yml
- group: design
  href: https://artifacts.apis.io/rock-the-bells/data-model/rock-the-bells-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rock-the-bells-data-model.yml
- group: design
  href: https://artifacts.apis.io/rock-the-bells/errors/rock-the-bells-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rock-the-bells-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/rock-the-bells/authentication/rock-the-bells-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rock-the-bells-authentication.yml
- group: design
  href: https://artifacts.apis.io/rock-the-bells/conformance/rock-the-bells-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rock-the-bells-conformance.yml
- group: design
  href: https://artifacts.apis.io/rock-the-bells/lifecycle/rock-the-bells-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rock-the-bells-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rock-the-bells/lifecycle/rock-the-bells-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rock-the-bells-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/rock-the-bells/plans/rock-the-bells-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rock-the-bells-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rock-the-bells/rate-limits/rock-the-bells-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rock-the-bells-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/rock-the-bells/packages/rock-the-bells-packages.yml
  title: ''
  type: Packages
  url: packages/rock-the-bells-packages.yml
- group: auth
  href: https://artifacts.apis.io/rock-the-bells/security/rock-the-bells-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rock-the-bells-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://shop.rockthebells.com/blogs/articles
- group: operate
  title: ''
  type: Support
  url: https://shop.rockthebells.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://shop.rockthebells.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.rockthebells.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.rockthebells.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://shop.rockthebells.com/policies/refund-policy
- group: commercial
  href: https://artifacts.apis.io/rock-the-bells/terms/rock-the-bells-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rock-the-bells-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rock-the-bells/privacy/rock-the-bells-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rock-the-bells-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rock-the-bells/eligibility/rock-the-bells-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rock-the-bells-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rock-the-bells/ai-preferences/rock-the-bells-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rock-the-bells-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rock-the-bells/data-license/rock-the-bells-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rock-the-bells-data-license.yml
created: '2026-08-26'
description: 'Rock The Bells is the hip-hop culture brand and direct-to-consumer merchandise retailer founded by LL COOL J, describing itself on its own storefront as "The Home For All Things Classic and Timeless Hip-Hop". It sells apparel and accessories and publishes editorial across five blogs (features, artists, videos, From Jamaica to the Bronx, and COHH). It ships no developer program and no OpenAPI, but it does serve a live, anonymously callable agent commerce surface: a Universal Commerce Protocol (UCP 2026-04-08) merchant profile at /.well-known/ucp, a 13-tool Model Context Protocol server at /api/ucp/mcp, a fully introspectable Storefront GraphQL API, and an agent instruction document at /llms.txt and /agents.md that its robots.txt and a purpose-built sitemap_agentic_discovery.xml both point at. Discovery is open; payment is gated by a stated human-approval invariant rather than by a credential.'
image: https://shop.rockthebells.com/cdn/shop/files/RTB-Logo_dbd6e9a5-9b51-485a-970c-04d742548a60.png?v=1749612774
json_schemas:
- name: Rock The Bells UCP/MCP tool input schemas
  property_count: 0
  slug: rock-the-bells-ucp-tool-schemas
layout: provider
mcp_servers:
- description: 'Rock The Bells serves a live, anonymously-listable Model Context Protocol server on its own storefront host at https://shop.rockthebells.com/api/ucp/mcp. It implements the Universal Commerce Protocol '
  name: Rock The Bells Commerce MCP Server (UCP)
  slug: rock-the-bells-commerce-mcp-server-ucp
modified: '2026-08-26'
name: Rock The Bells
nav: Providers
network: true
overview: 'Rock The Bells is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Merchandise, and Apparel.


  Rock The Bells'' developer surface includes documentation, authentication, engineering blog, support, and 28 more developer resources.'
plans:
- name: Rock The Bells Plans Pricing
  plan_count: 0
  slug: rock-the-bells-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Rock The Bells Rate Limits
  slug: rock-the-bells-rate-limits
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 25.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 17.3
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 25.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rock-the-bells/rock-the-bells-2026-09-02T154032.png
security:
- kind: authentication
  name: Rock The Bells Authentication
  slug: rock-the-bells-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Rock The Bells Domain Security
  slug: rock-the-bells-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: rock-the-bells-browse-catalog
  slug: rock-the-bells-browse-catalog
  url: https://artifacts.apis.io/rock-the-bells/skills/rock-the-bells-browse-catalog.md
- name: rock-the-bells-build-cart
  slug: rock-the-bells-build-cart
  url: https://artifacts.apis.io/rock-the-bells/skills/rock-the-bells-build-cart.md
- name: rock-the-bells-complete-purchase
  slug: rock-the-bells-complete-purchase
  url: https://artifacts.apis.io/rock-the-bells/skills/rock-the-bells-complete-purchase.md
slug: rock-the-bells
tags:
- Company
- Retail
- E-Commerce
- Merchandise
- Apparel
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- GraphQL
- Media
- Music
- Hip-Hop
website: https://shop.rockthebells.com/
---
