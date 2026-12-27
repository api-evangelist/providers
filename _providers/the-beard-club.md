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
    agent_skills: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Native Shopify Universal Commerce Protocol (UCP 2026-04-08) shopping service, exposed as a Model Context Protocol endpoint for agent-driven commerce — catalog search, cart, checkout, fulfillment, disc
  name: The Beard Club UCP Shopping MCP
  slug: the-beard-club-ucp-shopping-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://thebeardclub.com/blogs/beard-culture
- group: company
  title: ''
  type: BlogRSS
  url: https://thebeardclub.com/blogs/beard-culture.atom
- group: company
  title: ''
  type: Website
  url: https://thebeardclub.com
- group: docs
  title: ''
  type: Documentation
  url: https://thebeardclub.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/the-beard-club/llms/the-beard-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-beard-club-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-beard-club/mcp/the-beard-club-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-beard-club-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-beard-club/well-known/the-beard-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-beard-club-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-beard-club/authentication/the-beard-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-beard-club-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-beard-club/scopes/the-beard-club-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-beard-club-scopes.yml
- group: design
  href: https://artifacts.apis.io/the-beard-club/conformance/the-beard-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-beard-club-conformance.yml
- group: design
  href: https://artifacts.apis.io/the-beard-club/conventions/the-beard-club-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-beard-club-conventions.yml
- group: auth
  href: https://artifacts.apis.io/the-beard-club/security/the-beard-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-beard-club-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-beard-club/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebeardclub.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thebeardclub.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/the-beard-club/terms/the-beard-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-beard-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-beard-club/privacy/the-beard-club-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-beard-club-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-beard-club/eligibility/the-beard-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-beard-club-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-beard-club/ai-preferences/the-beard-club-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-beard-club-ai-preferences.yml
created: '2026-07-17'
description: 'The Beard Club is a men''s grooming and beard-care brand selling beard oils, balms, washes, aftershave, grooming kits, trimmers, and subscription grooming boxes through its Shopify-powered online store at thebeardclub.com. Beyond the consumer storefront, the store is agent-commerce ready: it implements the Universal Commerce Protocol (UCP 2026-04-08) with a native Model Context Protocol (MCP) endpoint at /api/ucp/mcp, a machine-readable /llms.txt and /agents.md, UCP service discovery at /.well-known/ucp, Shopify Customer Account OpenID Connect authentication, and read-only product and collection JSON endpoints — so AI shopping assistants can search the catalog, build carts, and complete buyer-approved checkouts programmatically.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-beard-club.png
layout: provider
mcp_servers:
- description: Remote MCP server at thebeardclub.com over HTTP; 5 tools listed.
  name: The Beard Club MCP Server
  slug: the-beard-club-ucp-shopping
modified: '2026-10-06'
name: The Beard Club
nav: Providers
network: true
overview: 'The Beard Club is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Men''s Grooming, and Consumer Goods.


  The Beard Club''s developer surface includes engineering blog, documentation, authentication, and 16 more developer resources.'
random_paper: 23
scopes:
- name: The Beard Club Scopes
  scope_count: 4
  slug: the-beard-club-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-beard-club/the-beard-club-2026-09-02T163330.png
security:
- kind: authentication
  name: The Beard Club Authentication
  slug: the-beard-club-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: The Beard Club Domain Security
  slug: the-beard-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Shop and checkout at The Beard Club (UCP)
  slug: the-beard-club-shop-and-checkout
  url: https://artifacts.apis.io/the-beard-club/skills/the-beard-club-shop-and-checkout.md
slug: the-beard-club
tags:
- Company
- E-Commerce
- Retail
- Men's Grooming
- Consumer Goods
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Subscription
website: https://thebeardclub.com
---
