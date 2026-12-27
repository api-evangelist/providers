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
- description: 'Agent-driven commerce surface for the Teabox Shopify store, implementing the Universal Commerce Protocol (UCP) over a hosted MCP endpoint. Supports catalog search/lookup, cart, checkout, fulfillment, '
  name: Teabox Agent Commerce (UCP)
  slug: teabox-agent-commerce-ucp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/teabox/mcp/teabox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teabox-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teabox/well-known/teabox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teabox-well-known.yml
- group: agent
  href: https://artifacts.apis.io/teabox/llms/teabox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teabox-llms.txt
- group: auth
  href: https://artifacts.apis.io/teabox/authentication/teabox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teabox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/teabox/scopes/teabox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/teabox-scopes.yml
- group: auth
  href: https://artifacts.apis.io/teabox/security/teabox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teabox-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teabox.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teabox.com/policies/terms-of-service
- group: company
  title: ''
  type: Website
  url: https://www.teabox.com
- group: commercial
  href: https://artifacts.apis.io/teabox/terms/teabox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teabox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teabox/privacy/teabox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teabox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teabox/eligibility/teabox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teabox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/teabox/ai-preferences/teabox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/teabox-ai-preferences.yml
created: '2026-07-17'
description: 'Teabox is a premium loose-leaf tea brand and direct-to-consumer e-commerce company backed by Accel. It sources fresh Darjeeling, Assam, Nilgiri and other Indian teas direct from gardens and ships them globally through its online store. The storefront runs on Shopify, which exposes an agent-commerce surface built on the Universal Commerce Protocol (UCP): a hosted shopping MCP endpoint, a machine-readable llms.txt / agents.md, and OpenID Connect authentication via the Shopify Customer Account API (including a customer-account MCP scope). Buyer checkout always requires explicit human approval. This profile was surfaced as an Accel portfolio company and enriched from Teabox''s public agent-facing surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teabox.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.teabox.com over HTTP; 5 tools listed.
  name: Teabox MCP Server
  slug: teabox-ucp-shopping
modified: '2026-07-21'
name: Teabox
nav: Providers
network: true
overview: 'Teabox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Tea, Food and Beverage, and E-Commerce.


  Teabox''s developer surface includes authentication and 12 more developer resources.'
random_paper: 3
scopes:
- name: Teabox Scopes
  scope_count: 4
  slug: teabox-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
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
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teabox/teabox-2026-09-02T162641.png
security:
- kind: authentication
  name: Teabox Authentication
  slug: teabox-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Teabox Domain Security
  slug: teabox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teabox
tags:
- Company
- Consumer
- Tea
- Food and Beverage
- E-Commerce
- Retail
- Shopify
- Agentic Commerce
website: https://www.teabox.com
---
