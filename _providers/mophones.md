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
- description: The Shopify-native Universal Commerce Protocol (UCP) surface for the Mophones storefront — a published UCP merchant profile plus a UCP-over-MCP shopping endpoint that agents use to search the catalog,
  name: Mophones Agentic Commerce (UCP)
  slug: mophones-agentic-commerce-ucp
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://mophones.co
- group: agent
  href: https://artifacts.apis.io/mophones/llms/mophones-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mophones-llms.txt
- group: agent
  href: https://artifacts.apis.io/mophones/well-known/mophones-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mophones-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mophones/mcp/mophones-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mophones-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mophones/security/mophones-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mophones-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mophones.co/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mophones.co/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/mophones/terms/mophones-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mophones-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mophones/privacy/mophones-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mophones-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mophones/eligibility/mophones-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mophones-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mophones/data-license/mophones-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mophones-data-license.yml
created: '2026-07-17'
description: Mophones (MoPhones) is a Nairobi, Kenya based fintech and recommerce company building accessible device-financing and re-commerce infrastructure for Africa, starting with premium refurbished smartphones from brands like Apple and Samsung sold with flexible weekly-installment and pay-on-delivery plans. The consumer storefront runs on Shopify at mophones.co and does not expose a first-party developer API; its only programmatic surface is the Shopify-provided agentic-commerce layer — a published Universal Commerce Protocol (UCP) profile at /.well-known/ucp and a live UCP-over-MCP shopping endpoint at /api/ucp/mcp that lets buyer-approved AI shopping agents search the catalog, build carts, and complete Shop Pay checkouts. Mophones is backed by Speedinvest and was noted as the first African startup to secure NICE financing from STV.
image: https://mophones.co/cdn/shop/files/MO-Logo-01-White-Background-Navy_Logo.jpg?v=1692099098
layout: provider
mcp_servers:
- description: Remote MCP server at mophones.co over HTTP; 5 tools listed.
  name: Mophones MCP Server
  slug: mophones-ucp-shopping
modified: '2026-07-20'
name: Mophones
nav: Providers
network: true
overview: Mophones is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Commerce, Agentic Commerce, and Universal Commerce Protocol.
random_paper: 33
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 13.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mophones/mophones-2026-08-07T184253.png
security:
- kind: domain-security
  name: Mophones Domain Security
  slug: mophones-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mophones
tags:
- Company
- E-Commerce
- Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Fintech
- Recommerce
- Africa
website: https://mophones.co
---
