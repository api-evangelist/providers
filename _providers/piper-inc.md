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
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-driven commerce for the Piper storefront over the Universal Commerce Protocol (UCP), exposed as an MCP endpoint on the store's Shopify platform (store id 9256256). Catalog search/lookup, cart, c
  name: Piper Commerce (UCP)
  slug: piper-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.playpiper.in/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://playpiper.in
- group: company
  title: ''
  type: Blog
  url: https://www.playpiper.in/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.playpiper.in/pages/getsupport
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.playpiper.in/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.playpiper.in/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/piper-inc/mcp/piper-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/piper-inc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/piper-inc/authentication/piper-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/piper-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/piper-inc/scopes/piper-inc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/piper-inc-scopes.yml
- group: agent
  href: https://artifacts.apis.io/piper-inc/well-known/piper-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/piper-inc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/piper-inc/llms/piper-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piper-inc-llms.txt
- group: design
  href: https://artifacts.apis.io/piper-inc/conformance/piper-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piper-inc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/piper-inc/security/piper-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piper-inc-domain-security.yml
created: '2026-07-17'
description: 'Piper (Piper Learning, Inc. / Piper LLC) is an educational-technology company that makes hands-on STEM learning kits — most notably the Piper Computer Kit, a buildable wooden computer that teaches circuitry and coding through Minecraft, and Piper Make, a browser-based platform for exploring electronics and Python. Its consumer storefront runs on Shopify and exposes an agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile with an MCP endpoint plus Shopify Customer Account OpenID Connect, letting AI shopping agents search the catalog, build carts, and check out with explicit buyer approval. Surfaced as a 500 Global portfolio company and enriched from its live public agent/discovery surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/piper-inc.png
layout: provider
mcp_servers:
- description: Remote MCP server at piper-llc.myshopify.com; 5 tools listed.
  name: Piper MCP Server
  slug: piper-ucp-shopping
modified: '2026-10-06'
name: Piper
nav: Providers
network: true
overview: 'Piper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, STEM, and Hardware.


  Piper''s developer surface includes engineering blog, support, authentication, and 10 more developer resources.'
random_paper: 23
scopes:
- name: Piper Scopes
  scope_count: 4
  slug: piper-inc-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 18.4
      score: 29.1
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/piper-inc/piper-inc-2026-09-02T151319.png
security:
- kind: authentication
  name: Piper Authentication
  slug: piper-inc-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Piper Domain Security
  slug: piper-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: piper-inc
tags:
- Company
- Education
- EdTech
- STEM
- Hardware
- E-Commerce
- Agentic Commerce
- MCP
- Shopify
website: https://playpiper.in
---
