---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-commerce MCP endpoint advertised in the store's llms.txt ("This store implements the Universal Commerce Protocol ... POST https://myserenitykids.com/api/ucp/mcp ... Use the MCP tools/list method
  name: Serenity Kids Universal Commerce Protocol (UCP) MCP Server
  slug: ucp-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/serenitykids/rate-limits/serenitykids-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serenitykids-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/serenitykids/conventions/serenitykids-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/serenitykids-conventions.yml
- group: design
  href: https://artifacts.apis.io/serenitykids/conventions/serenitykids-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serenitykids-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serenitykids/authentication/serenitykids-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serenitykids-authentication.yml
- group: design
  href: https://artifacts.apis.io/serenitykids/lifecycle/serenitykids-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serenitykids-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serenitykids/conformance/serenitykids-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serenitykids-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serenitykids/llms/serenitykids-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serenitykids-llms.txt
- group: agent
  href: https://artifacts.apis.io/serenitykids/well-known/serenitykids-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serenitykids-well-known.yml
- group: other
  href: https://artifacts.apis.io/serenitykids/hosts/serenitykids-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serenitykids-hosts.yml
- group: build
  href: https://artifacts.apis.io/serenitykids/integrations/serenitykids-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/serenitykids-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/serenitykids/vendors/serenitykids-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/serenitykids-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://myserenitykids.com
- group: auth
  href: https://artifacts.apis.io/serenitykids/security/serenitykids-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serenitykids-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://myserenitykids.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://myserenitykids.com/pages/gorgias
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myserenitykids.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myserenitykids.com/pages/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Serenity Kids operates no API of its own; the only machine-readable surfaces under myserenitykids.com are Shopify platform products (the UCP MCP server at /api/ucp/mcp advertised in the Shopify-generated llms.txt, and the Storefront /api/graphql), and no OpenAPI, AsyncAPI, GraphQL schema, proto or WSDL is published by the company.
  evidence:
  - status: 200
    url: https://myserenitykids.com/llms.txt
  - status: 200
    url: https://myserenitykids.com/.well-known/ucp
  - status: 200
    url: https://myserenitykids.com/api/ucp/mcp
  reason: tenant-only
  state: none
created: '2026-12-21'
description: Serenity Kids is a parent-founded US baby and toddler food brand (tagline "Power to the Littles") selling savory meat and organic veggie pouches, dairy-free smoothies with grass-fed collagen, grain-free puffs and A2 infant formula, focused on quality protein, whole-food ingredients, no added sweeteners and regenerative farming. It sells direct through its Shopify storefront at myserenitykids.com with subscriptions and rewards, and through retail stores. No public developer API is published.
image: https://myserenitykids.com/cdn/shop/files/Best_Seller_194de610-9013-4c89-a2c4-5147d5cbba89.png?v=1756219825
layout: provider
mcp_servers:
- description: ''
  name: Serenity Kids MCP Server
  slug: mcp
- description: Shopify platform Universal Commerce Protocol (UCP) MCP server running under the Serenity Kids storefront, advertised in the store llms.txt. Live initialize and tools/list (anonymous JSON-RPC POST, 202
  name: Serenity Kids UCP MCP Server
  slug: serenity-kids-ucp-mcp-server
modified: '2026-12-24'
name: Serenity Kids
nav: Providers
network: true
overview: 'Serenity Kids is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Baby Food, Consumer Packaged Goods, Food and Beverage, and E-Commerce.


  Serenity Kids'' developer surface includes authentication, engineering blog, support, and 14 more developer resources.'
plans:
- name: Serenity Kids Plans Pricing
  plan_count: 0
  slug: serenitykids-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Serenity Kids Rate Limits
  slug: serenitykids-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Serenity Kids Authentication
  slug: serenitykids-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Serenity Kids Domain Security
  slug: serenitykids-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serenitykids
tags:
- Company
- Baby Food
- Consumer Packaged Goods
- Food and Beverage
- E-Commerce
- Organic
- Shopify
website: https://myserenitykids.com
---
