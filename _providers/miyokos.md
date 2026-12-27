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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://miyokos.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miyokos.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.miyokos.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/miyokos/well-known/miyokos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/miyokos-well-known.yml
- group: agent
  href: https://artifacts.apis.io/miyokos/llms/miyokos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miyokos-llms.txt
- group: agent
  href: https://artifacts.apis.io/miyokos/mcp/miyokos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/miyokos-mcp.yml
- group: auth
  href: https://artifacts.apis.io/miyokos/authentication/miyokos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/miyokos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/miyokos/security/miyokos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miyokos-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/miyokos/terms/miyokos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/miyokos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/miyokos/privacy/miyokos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/miyokos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/miyokos/eligibility/miyokos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/miyokos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/miyokos/ai-preferences/miyokos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/miyokos-ai-preferences.yml
created: '2026-07-17'
description: 'Miyoko''s Creamery (miyokos.com) is a plant-based dairy company in the planetary-health sector, backed by Obvious Ventures, making vegan butter and cheese from cultured cashews, oats, and legumes. The company does not publish a first-party developer REST API; its digital surface is a Shopify-hosted storefront. That storefront exposes a genuine agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a hosted shopping MCP endpoint for search/cart/checkout, Shopify Customer Account OIDC/OAuth for identity, and an /llms.txt with agent instructions. This profile was enriched by probing that public surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/miyokos.png
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: Miyoko's Creamery Shopping (UCP)
  slug: miyoko-s-creamery-shopping-ucp
modified: '2026-07-20'
name: Miyokos
nav: Providers
network: true
overview: 'Miyokos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Planetary Health, Plant-Based, Food and Beverage, and E-Commerce.


  Miyokos'' developer surface includes authentication and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/miyokos/miyokos-2026-08-07T183958.png
security:
- kind: authentication
  name: Miyokos Authentication
  slug: miyokos-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Miyokos Domain Security
  slug: miyokos-domain-security
  summary_line: TLSv1.3 · HSTS
slug: miyokos
tags:
- Company
- Planetary Health
- Plant-Based
- Food and Beverage
- E-Commerce
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
website: https://miyokos.com
---
