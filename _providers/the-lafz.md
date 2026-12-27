---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Lafz direct-to-consumer storefront on Shopify, with an agent-commerce surface over the Universal Commerce Protocol (UCP) MCP server plus read-only product/collection JSON endpoints and Shopify cus
  name: Lafz Storefront (Shopify UCP)
  slug: lafz-storefront-shopify-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://thelafz.com
- group: other
  title: ''
  type: Store
  url: https://lafz.com
- group: agent
  href: https://artifacts.apis.io/the-lafz/mcp/the-lafz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-lafz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-lafz/llms/the-lafz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-lafz-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-lafz/well-known/the-lafz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-lafz-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-lafz/authentication/the-lafz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-lafz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-lafz/security/the-lafz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-lafz-domain-security.yml
- group: design
  href: https://artifacts.apis.io/the-lafz/conventions/the-lafz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-lafz-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-lafz/conformance/the-lafz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-lafz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-lafz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lafz.com/policies/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://lafz.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://lafz.com/blogs/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-lafz
- group: other
  href: https://artifacts.apis.io/the-lafz/privacy/the-lafz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-lafz-privacy-policy.yml
created: '2026-07-17'
description: 'Lafz is a halal-certified cosmetics and personal-care brand, founded in 2019 and headquartered in Singapore as part of the Believe PTE FMCG group. It sells hair care, skin care, makeup, a caffeine range, deodorants and fragrance made without alcohol, parabens or animal by-products. The direct-to-consumer storefront at lafz.com runs on Shopify and exposes real agent-facing surfaces: a Shopify customer-account OpenID Connect provider, an /llms.txt agent guide, and a Universal Commerce Protocol (UCP) shopping MCP server for buyer-approved agent-driven checkout. thelafz.com is the corporate "halal compliant factories" site. Added to the API Evangelist network as an Accel portfolio-graph lead and enriched from its live public surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-lafz.png
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server exposing the Lafz storefront as agent-callable shopping tools via the Universal Commerce Protocol (ucp.dev). Buyer approval is required to complete any payment.
  name: Lafz Shopping MCP (Shopify UCP)
  slug: lafz-shopping-mcp-shopify-ucp
modified: '2026-07-21'
name: The Lafz
nav: Providers
network: true
overview: 'The Lafz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cosmetics, Personal Care, and E-Commerce.


  The Lafz''s developer surface includes authentication, support, engineering blog, and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-lafz/the-lafz-2026-09-02T163401.png
security:
- kind: authentication
  name: The Lafz Authentication
  slug: the-lafz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Lafz Domain Security
  slug: the-lafz-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: lafz-shop
  slug: the-lafz-shop
  url: https://artifacts.apis.io/the-lafz/skills/the-lafz-shop.md
slug: the-lafz
tags:
- Company
- Consumer
- Cosmetics
- Personal Care
- E-Commerce
- Halal
- Shopify
- Agentic Commerce
website: https://thelafz.com
---
