---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://babymori.com/blogs/journal.atom
- group: company
  title: ''
  type: Website
  url: https://babymori.com
- group: company
  title: ''
  type: Blog
  url: https://babymori.com/blogs/journal
- group: operate
  title: ''
  type: Support
  url: https://babymori.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://babymori.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://babymori.com/pages/privacy-policy
- group: agent
  href: https://artifacts.apis.io/mori/well-known/mori-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mori-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mori/security/mori-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mori-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mori/mcp/mori-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mori-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mori/llms/mori-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mori-llms.txt
- group: auth
  href: https://artifacts.apis.io/mori/authentication/mori-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mori-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mori/scopes/mori-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mori-scopes.yml
- group: design
  href: https://artifacts.apis.io/mori/conformance/mori-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mori-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mori/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mori/terms/mori-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mori-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mori/privacy/mori-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mori-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mori/eligibility/mori-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mori-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mori/data-license/mori-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mori-data-license.yml
created: '2026-07-17'
description: 'MORI (Baby Mori) is a UK-based, online-first baby and children''s brand founded in 2015 by Akin Onal, known for soft essentials made from a proprietary bamboo and organic cotton fabric blend. Its direct-to-consumer range spans sleepwear, daywear, footwear, blankets and muslins, nursery and home goods, and a Sleep Club subscription, shipping across the UK, US, and Europe. MORI operates as a Shopify-hosted e-commerce business and does not publish a first-party developer API. Its machine-readable surface is provided natively by the Shopify platform: a live Storefront MCP server at /api/mcp (search_catalog, get_cart, update_cart, get_product_details, search_shop_policies_and_faqs), a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an agent-instructions /llms.txt (mirrored at /agents.md), and the Shopify Customer Account API OIDC/OAuth discovery. This profile was surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mori.png
layout: provider
mcp_servers:
- description: Remote MCP server at babymori.com.
  name: MORI Storefront MCP
  slug: mori-storefront-mcp
modified: '2026-10-06'
name: MORI
nav: Providers
network: true
overview: 'MORI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Baby Products, and Consumer Goods.


  MORI''s developer surface includes engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 39
scopes:
- name: MORI Scopes
  scope_count: 4
  slug: mori-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 18.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.3
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/mori/mori-2026-08-07T184304.png
security:
- kind: authentication
  name: MORI Authentication
  slug: mori-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MORI Domain Security
  slug: mori-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: mori-shop-catalog
  slug: mori-shop-catalog
  url: https://artifacts.apis.io/mori/skills/mori-shop-catalog.md
slug: mori
tags:
- Company
- Retail
- E-Commerce
- Baby Products
- Consumer Goods
- Apparel
- Direct to Consumer
- Shopify
- MCP
- Agent-Native
- Universal Commerce Protocol
website: https://babymori.com
---
