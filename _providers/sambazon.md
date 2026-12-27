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
    error_semantics: documented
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The agent-facing commerce surface of the SAMBAZON online store. The merchant profile at /.well-known/ucp advertises the Universal Commerce Protocol (versions 2026-04-08 and 2026-01-23) over an MCP/JSO
  name: SAMBAZON Storefront Agentic Commerce (UCP/MCP)
  slug: sambazon-storefront-agentic-commerce-ucpmcp
- description: 'Read-only, unauthenticated Shopify storefront JSON endpoints published on the SAMBAZON store host and named in its own agents.md/llms.txt: /products.json, /products/{handle}.json, /collections/{handle'
  name: SAMBAZON Storefront Product JSON
  slug: sambazon-storefront-product-json
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sambazon/security/sambazon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sambazon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sambazon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sambazon.com/agents.md
- group: agent
  href: https://artifacts.apis.io/sambazon/llms/sambazon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sambazon-llms.txt
- group: agent
  href: https://artifacts.apis.io/sambazon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sambazon/mcp/sambazon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sambazon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sambazon/well-known/sambazon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sambazon-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sambazon/authentication/sambazon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sambazon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sambazon/scopes/sambazon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sambazon-scopes.yml
- group: design
  href: https://artifacts.apis.io/sambazon/conventions/sambazon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sambazon-conventions.yml
- group: design
  href: https://artifacts.apis.io/sambazon/errors/sambazon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sambazon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sambazon/conformance/sambazon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sambazon-conformance.yml
- group: design
  href: https://artifacts.apis.io/sambazon/lifecycle/sambazon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sambazon-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sambazon.com/pages/blog
- group: operate
  title: ''
  type: Support
  url: https://help.sambazon.com/hc/en-us/requests/new
- group: start
  title: ''
  type: SignUp
  url: https://www.sambazon.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sambazon.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sambazon.com/policies/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/sambazon_stock/
- group: commercial
  href: https://artifacts.apis.io/sambazon/terms/sambazon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sambazon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sambazon/privacy/sambazon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sambazon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sambazon/eligibility/sambazon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sambazon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sambazon/ai-preferences/sambazon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sambazon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sambazon/data-license/sambazon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sambazon-data-license.yml
created: '2026-08-05'
description: 'SAMBAZON (Sustainable Management of the Brazilian Amazon) is a San Clemente, California organic açaí food and beverage company founded in 2000, selling frozen açaí bowls, smoothie packs, bowl blends and juices through grocery, food service and its own direct-to-consumer store in 45+ countries. It is not a software vendor and publishes no developer program, but its Shopify-hosted storefront at www.sambazon.com exposes a real, public, machine-readable agentic-commerce surface: an llms.txt and agents.md agent instruction set, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a UCP/MCP JSON-RPC endpoint at /api/ucp/mcp, Shopify customer-account OpenID Connect metadata, and read-only storefront product/collection JSON endpoints.'
image: https://www.sambazon.com/cdn/shop/files/EnjoyTheDelicousPowersOfAcai_DefaultMetaImageV2.jpg?v=1738620841&width=1000
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: SAMBAZON Storefront UCP/MCP Server
  slug: sambazon-storefront-ucp-mcp-server
modified: '2026-08-05'
name: Sambazon
nav: Providers
network: true
overview: 'Sambazon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, E-Commerce, and Agentic Commerce.


  Sambazon''s developer surface includes documentation, authentication, engineering blog, support, signup flow, and 19 more developer resources.'
random_paper: 19
scopes:
- name: Sambazon Scopes
  scope_count: 4
  slug: sambazon-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 26.1
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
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
screenshot: https://apis.io/screenshots/sambazon/sambazon-2026-09-02T154343.png
security:
- kind: authentication
  name: Sambazon Authentication
  slug: sambazon-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sambazon Domain Security
  slug: sambazon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sambazon
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Retail
- Sustainability
website: https://www.sambazon.com/
---
