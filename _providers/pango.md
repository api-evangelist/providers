---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pango/plans/pango-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pango-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pango/security/pango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pango-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pango.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://pango.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pango.ai/book-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pango.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pango.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pango.ai/status/pango
- group: operate
  title: ''
  type: Support
  url: https://pango.ai/book-demo
- group: commercial
  href: https://artifacts.apis.io/pango/terms/pango-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pango-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pango/privacy/pango-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pango-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pango/eligibility/pango-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pango-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pango/ai-preferences/pango-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pango-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pango/data-license/pango-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pango-data-license.yml
created: '2026-07-17'
description: Pango is a Y Combinator (Summer 2026) startup building an AI-powered operating system for e-commerce post-purchase and logistics operations. The platform positions itself as an "agentic OS" — autonomous AI agents that handle back-office logistics tasks — and consolidates multi-carrier delivery management, checkout delivery options, branded order tracking, and returns processing into a single unified system. Pango advertises multi-carrier orchestration across 100+ shipping providers with AI-powered routing and rate optimization, self-service return portals with automated approvals, warehouse pick-and-pack automation, and AI agents that resolve exceptions and automate workflows. It integrates with major commerce platforms (Shopify, WooCommerce, BigCommerce, Magento, Salesforce Commerce, NetSuite) and 100+ carrier, WMS, marketing, and support partners. Added to the API Evangelist network as a Y Combinator portfolio lead; as of this enrichment pass the company markets an "API-first
  architecture" but publishes no public developer documentation, API reference, OpenAPI spec, or SDK.
image: https://pango.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at api.pango.ai over HTTP.
  name: Pango MCP Server
  slug: pango
modified: '2026-07-20'
name: Pango
nav: Providers
network: true
overview: 'Pango is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Logistics, Shipping, and Fulfillment.


  Pango''s developer surface includes pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Pango Plans Pricing
  plan_count: 2
  slug: pango-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 11.9
  previous_composite: 21.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pango/pango-2026-08-07T191333.png
security:
- kind: domain-security
  name: Pango Domain Security
  slug: pango-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pango
tags:
- Company
- E-Commerce
- Logistics
- Shipping
- Fulfillment
- Returns
- Order Tracking
- Artificial Intelligence
- Agents
- Y Combinator
website: https://pango.ai/
---
