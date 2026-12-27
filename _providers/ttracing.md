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
- description: 'Agent-commerce surface for the TTRacing Shopify store: a hosted UCP shopping MCP endpoint plus unauthenticated read-only product/collection JSON browsing.'
  name: TTRacing Storefront (UCP Agent Commerce)
  slug: ttracing-storefront-ucp-agent-commerce
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://ttracing.my
- group: agent
  href: https://artifacts.apis.io/ttracing/mcp/ttracing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ttracing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ttracing/llms/ttracing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ttracing-llms.txt
- group: agent
  href: https://artifacts.apis.io/ttracing/well-known/ttracing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ttracing-well-known.yml
- group: design
  href: https://artifacts.apis.io/ttracing/conventions/ttracing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ttracing-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ttracing/security/ttracing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ttracing-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ttracing.my/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ttracing.my/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ttracing/terms/ttracing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ttracing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ttracing/privacy/ttracing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ttracing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ttracing/eligibility/ttracing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ttracing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ttracing/ai-preferences/ttracing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ttracing-ai-preferences.yml
created: '2026-07-17'
description: 'TTRacing is a Malaysian gaming chair and gaming furniture brand selling ergonomic gaming chairs, office chairs, and accessories through an online Shopify storefront at ttracing.my. The store is agent-commerce ready: it publishes an llms.txt and agents.md with explicit agent instructions, a UCP (Universal Commerce Protocol) discovery document at /.well-known/ucp, and a hosted Model Context Protocol (MCP) endpoint that lets AI shopping agents search the catalog, build carts, and run buyer-approved checkout. Human customer accounts are handled via Shopify''s OpenID Connect / OAuth 2.0 authorization server. Surfaced as a 500 Global portfolio company and enriched from live probes of its public agent-facing surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ttracing.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP; 5 tools listed.
  name: TTRacing UCP Shopping MCP
  slug: ttracing-ucp-shopping-mcp
modified: '2026-07-21'
name: TTRacing
nav: Providers
network: true
overview: TTRacing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming Chairs, Gaming Furniture, E-Commerce, and Retail.
random_paper: 20
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 12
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
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ttracing/ttracing-2026-09-02T164508.png
security:
- kind: domain-security
  name: TTRacing Domain Security
  slug: ttracing-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ttracing
tags:
- Company
- Gaming Chairs
- Gaming Furniture
- E-Commerce
- Retail
- Agentic Commerce
- MCP
- Shopify
- Malaysia
website: https://ttracing.my
---
