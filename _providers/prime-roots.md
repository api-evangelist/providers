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
- description: 'The Prime Roots Shopify storefront''s agent-facing commerce surface: a UCP merchant profile, a hosted MCP endpoint for catalog/cart/checkout, and read-only storefront JSON endpoints.'
  name: Prime Roots Storefront (Agentic Commerce)
  slug: prime-roots-storefront-agentic-commerce
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.primeroots.com/en-us/blogs/learn
- group: company
  title: ''
  type: BlogRSS
  url: https://www.primeroots.com/en-us/blogs/learn.atom
- group: company
  title: ''
  type: Website
  url: https://primeroots.com
- group: company
  title: ''
  type: Blog
  url: https://www.primeroots.com/blogs/all
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primeroots.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.primeroots.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/prime-roots/llms/prime-roots-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prime-roots-llms.txt
- group: agent
  href: https://artifacts.apis.io/prime-roots/mcp/prime-roots-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prime-roots-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prime-roots/well-known/prime-roots-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prime-roots-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prime-roots/security/prime-roots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-roots-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prime-roots/terms/prime-roots-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prime-roots-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prime-roots/privacy/prime-roots-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prime-roots-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prime-roots/eligibility/prime-roots-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prime-roots-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prime-roots/ai-preferences/prime-roots-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prime-roots-ai-preferences.yml
created: '2026-07-17'
description: 'Prime Roots is a Berkeley, California foodtech company making koji- and plant-based deli meats and bacon marketed as "the clean deli meat" — no preservatives, nitrates, or celery salt. It sells direct-to-consumer and through foodservice, running its online store on Shopify. That storefront exposes a native agent-commerce surface: an llms.txt / agents.md agent guide, a Universal Commerce Protocol (UCP, https://ucp.dev) discovery document at /.well-known/ucp, and a hosted MCP endpoint at /api/ucp/mcp for agent-driven catalog search, cart, and buyer-approved checkout. Added to the API Evangelist network as a Prosus Ventures portfolio company and enriched from its live public discovery surfaces.'
image: https://www.primeroots.com/cdn/shop/files/logo.png
layout: provider
mcp_servers:
- description: 'Prime Roots operates a hosted, remote MCP endpoint as part of its Shopify storefront implementation of the Universal Commerce Protocol (UCP, https://ucp.dev). Agents POST JSON-RPC to the endpoint and '
  name: Prime Roots MCP Server
  slug: prime-roots-ucp
modified: '2026-10-06'
name: Prime Roots
nav: Providers
network: true
overview: 'Prime Roots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Plant-Based, Deli Meat, and Food Service.


  Prime Roots'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.44
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 13.4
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
screenshot: https://apis.io/screenshots/prime-roots/prime-roots-2026-09-02T152018.png
security:
- kind: domain-security
  name: Prime Roots Domain Security
  slug: prime-roots-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prime-roots
tags:
- Company
- Food Tech
- Plant-Based
- Deli Meat
- Food Service
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- E-Commerce
website: https://primeroots.com
---
