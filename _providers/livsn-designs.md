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
  url: https://livsndesigns.com/
- group: agent
  href: https://artifacts.apis.io/livsn-designs/mcp/livsn-designs-mcp.yml
  title: Livsn Designs UCP shopping MCP
  type: MCPServer
  url: mcp/livsn-designs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/livsn-designs/well-known/livsn-designs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livsn-designs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/livsn-designs/llms/livsn-designs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livsn-designs-llms.txt
- group: auth
  href: https://artifacts.apis.io/livsn-designs/authentication/livsn-designs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livsn-designs-authentication.yml
- group: design
  href: https://artifacts.apis.io/livsn-designs/conventions/livsn-designs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livsn-designs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/livsn-designs/security/livsn-designs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livsn-designs-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livsndesigns.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livsndesigns.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/livsn-designs/terms/livsn-designs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/livsn-designs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/livsn-designs/privacy/livsn-designs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/livsn-designs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/livsn-designs/eligibility/livsn-designs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/livsn-designs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/livsn-designs/ai-preferences/livsn-designs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/livsn-designs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/livsn-designs/data-license/livsn-designs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/livsn-designs-data-license.yml
created: '2026-07-17'
description: 'Livsn Designs is a Techstars-backed outdoor apparel brand that makes durable, minimalist technical clothing (its Flex Canvas pants and multi-use travel and hiking apparel) sold direct-to-consumer from a Shopify storefront at livsndesigns.com. It publishes no first-party developer API or documentation portal. Its only programmatic surface is the agent-commerce layer Shopify serves on the merchant''s own domain: a Universal Commerce Protocol (UCP) shopping MCP endpoint for agent-driven checkout, a Shopify Customer Account OIDC/OAuth2 authorization server, and an llms.txt / agents.md agent-instructions document. This profile captures that real agent surface; there is no bespoke API to catalog.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/livsn-designs.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.livsndesigns.com; 5 tools listed.
  name: Livsn Designs UCP shopping MCP
  slug: livsn-designs-ucp-shopping
modified: '2026-07-20'
name: Livsn Designs
nav: Providers
network: true
overview: 'Livsn Designs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Outdoor.


  Livsn Designs'' developer surface includes authentication and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livsn-designs/livsn-designs-2026-08-07T171741.png
security:
- kind: authentication
  name: Livsn Designs Authentication
  slug: livsn-designs-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Livsn Designs Domain Security
  slug: livsn-designs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: livsn-designs
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Outdoor
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
website: https://livsndesigns.com/
---
