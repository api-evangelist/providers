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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Universal Commerce Protocol agent-commerce surface for the PCA SKIN Shopify store — a hosted MCP endpoint (search_catalog, create_cart, create_checkout, update_checkout, complete_checkout) plus read-o
  name: PCA SKIN Agent Commerce (UCP)
  slug: pca-skin-agent-commerce-ucp
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://pcaskin.com/pages/blog
- group: agent
  href: https://artifacts.apis.io/pcaskin/mcp/pcaskin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pcaskin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pcaskin/well-known/pcaskin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pcaskin-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pcaskin/llms/pcaskin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pcaskin-llms.txt
- group: design
  href: https://artifacts.apis.io/pcaskin/conventions/pcaskin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pcaskin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pcaskin/security/pcaskin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pcaskin-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pcaskin.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pcaskin.com/policies/terms-of-service
- group: company
  title: ''
  type: Website
  url: https://pcaskin.com
created: '2026-07-17'
description: 'PCA SKIN is a professional skincare brand specializing in dermatologically tested chemical peels and result-oriented corrective products, positioned as a leading professional chemical-peel brand among estheticians and skincare professionals. The brand''s direct-to-consumer store at pcaskin.com is built on Shopify and exposes a modern agent-commerce surface: it implements the Universal Commerce Protocol (UCP) with a hosted MCP endpoint plus read-only storefront JSON, so AI shopping agents can discover the catalog, build carts, and drive buyer-approved checkout. Surfaced as a portfolio company of Norwest Venture Partners and enriched by the API Evangelist pipeline from the store''s published agent surface (/llms.txt, /.well-known/ucp).'
image: https://pcaskin.com/cdn/shop/files/PCA_SKIN_logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at pcaskin.com over HTTP; 5 tools listed.
  name: PCA SKIN (Universal Commerce Protocol)
  slug: pca-skin-universal-commerce-protocol
modified: '2026-10-06'
name: PCA SKIN
nav: Providers
network: true
overview: 'PCA SKIN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Cosmetics, and E-Commerce.


  PCA SKIN''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pcaskin/pcaskin-2026-08-07T191713.png
security:
- kind: domain-security
  name: PCA SKIN Domain Security
  slug: pcaskin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pcaskin
tags:
- Company
- Skincare
- Beauty
- Cosmetics
- E-Commerce
- Retail
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://pcaskin.com
---
