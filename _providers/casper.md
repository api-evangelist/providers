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
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/casper/security/casper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casper-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://casper.com/blogs/article/
- group: company
  title: ''
  type: BlogRSS
  url: https://casper.com/blogs/article.atom
- group: company
  title: ''
  type: Website
  url: https://casper.com
- group: agent
  href: https://artifacts.apis.io/casper/mcp/casper-mcp.yml
  title: Casper UCP shopping MCP
  type: MCPServer
  url: mcp/casper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/casper/well-known/casper-well-known.yml
  title: Casper .well-known discovery index
  type: WellKnown
  url: well-known/casper-well-known.yml
- group: agent
  href: https://artifacts.apis.io/casper/llms/casper-llms.txt
  title: Casper llms.txt agent instructions
  type: LLMsTxt
  url: llms/casper-llms.txt
- group: auth
  href: https://artifacts.apis.io/casper/authentication/casper-authentication.yml
  title: Casper authentication profile
  type: Authentication
  url: authentication/casper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/casper/scopes/casper-scopes.yml
  title: Casper OAuth scopes
  type: OAuthScopes
  url: scopes/casper-scopes.yml
- group: design
  href: https://artifacts.apis.io/casper/conventions/casper-conventions.yml
  title: Casper API/commerce conventions
  type: Conventions
  url: conventions/casper-conventions.yml
- group: auth
  href: https://artifacts.apis.io/casper/security/casper-domain-security.yml
  title: Casper domain security posture
  type: DomainSecurity
  url: security/casper-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casper.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casper.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/casper/terms/casper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casper/privacy/casper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casper/eligibility/casper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/casper/ai-preferences/casper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/casper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/casper/data-license/casper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/casper-data-license.yml
created: '2026-07-17'
description: 'Casper (Casper Sleep Inc.) is a direct-to-consumer sleep and home goods brand that sells mattresses, bedding, pillows, and sleep accessories online at casper.com and through retail partners. Its casper.com storefront runs on Shopify and exposes a modern agentic-commerce surface: a published llms.txt/agents.md with agent instructions, the Universal Commerce Protocol (UCP) merchant profile, a UCP shopping MCP endpoint for AI agents to search, cart, and check out, and Shopify Customer Account API OpenID Connect authentication. Casper was added to the API Evangelist network as a portfolio company of IVP and Slow Ventures and enriched from its live public agent/commerce surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/casper.png
layout: provider
mcp_servers:
- description: Remote MCP server at casper.com over HTTP; 5 tools listed.
  name: Casper UCP shopping MCP
  slug: casper-ucp-shopping
modified: '2026-10-06'
name: Casper
nav: Providers
network: true
overview: 'Casper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Sleep, and Mattresses.


  Casper''s developer surface includes engineering blog, authentication, and 16 more developer resources.'
random_paper: 38
scopes:
- name: Casper Scopes
  scope_count: 4
  slug: casper-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/casper/casper-2026-08-07T163102.png
security:
- kind: authentication
  name: Casper Authentication
  slug: casper-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Casper Domain Security
  slug: casper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: casper
tags:
- Company
- E-Commerce
- Retail
- Sleep
- Mattresses
- Direct to Consumer
- Agentic Commerce
- Shopify
website: https://casper.com
---
