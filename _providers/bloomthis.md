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
- description: Agent-facing commerce surface of the BloomThis Shopify store — a hosted UCP MCP endpoint for search-to-buyer-approved-checkout, the Shopify Customer Account OIDC/OAuth API, and the read-only storefron
  name: BloomThis Agent Commerce (UCP / Storefront)
  slug: bloomthis-agent-commerce-ucp-storefront
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://bloomthis.co
- group: company
  title: ''
  type: Blog
  url: https://bloomthis.co/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomthis.co/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloomthis.co/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/bloomthis/llms/bloomthis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloomthis-llms.txt
- group: agent
  href: https://artifacts.apis.io/bloomthis/well-known/bloomthis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomthis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bloomthis/mcp/bloomthis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bloomthis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bloomthis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/bloomthis/authentication/bloomthis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomthis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bloomthis/scopes/bloomthis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bloomthis-scopes.yml
- group: design
  href: https://artifacts.apis.io/bloomthis/conformance/bloomthis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomthis-conformance.yml
- group: design
  href: https://artifacts.apis.io/bloomthis/conventions/bloomthis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bloomthis-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bloomthis/security/bloomthis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomthis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bloomthis/terms/bloomthis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomthis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomthis/privacy/bloomthis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomthis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomthis/eligibility/bloomthis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomthis-eligibility.yml
created: '2026-07-17'
description: 'BloomThis is a Malaysian online florist and gifting brand (backed by 500 Global) offering fresh flower boxes, hand-tied bouquets, and weekly fresh-flower subscriptions, with a free personalised card and photo on every order and free same-day delivery across Kuala Lumpur, Selangor, Kedah, Penang, Negeri Sembilan, and Johor Bahru. Its Shopify storefront natively exposes an agent-commerce surface via the Universal Commerce Protocol (UCP): a hosted MCP endpoint at /api/ucp/mcp, an OpenID Connect / OAuth Customer Account API, and published /llms.txt and /agents.md instructions that let AI shopping agents search the catalog, build a cart, and run a buyer-approved checkout.'
image: https://bloomthis.co/cdn/shop/files/bloomthis-home-desktop_72fd684e-14fb-4cff-a9ac-c10a9e971094.jpg?v=1781515992&width=2048
layout: provider
mcp_servers:
- description: Remote MCP server at bloomthis.myshopify.com over HTTP; 5 tools listed.
  name: BloomThis MCP Server
  slug: bloomthis-ucp-shopping
modified: '2026-07-18'
name: BloomThis
nav: Providers
network: true
overview: 'BloomThis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flowers, Gifting, E-Commerce, and Retail.


  BloomThis'' developer surface includes engineering blog, authentication, and 14 more developer resources.'
random_paper: 17
scopes:
- name: BloomThis Scopes
  scope_count: 4
  slug: bloomthis-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 17.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.7
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 19.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomthis/bloomthis-2026-08-07T162638.png
security:
- kind: authentication
  name: BloomThis Authentication
  slug: bloomthis-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: BloomThis Domain Security
  slug: bloomthis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Shop BloomThis via UCP agent commerce
  slug: bloomthis-agent-commerce
  url: https://artifacts.apis.io/bloomthis/skills/bloomthis-agent-commerce.md
slug: bloomthis
tags:
- Company
- Flowers
- Gifting
- E-Commerce
- Retail
- Shopify
- Agentic Commerce
- MCP
- Malaysia
website: https://bloomthis.co
---
