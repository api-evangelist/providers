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
    error_semantics: derived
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The LifeStyles US store implements the Universal Commerce Protocol for agent-driven commerce. Agents discover the merchant profile at /.well-known/ucp and then call the JSON-RPC MCP endpoint to search
  name: LifeStyles US UCP Shopping (MCP)
  slug: lifestyles-us-ucp-shopping-mcp
- description: Unauthenticated read-only JSON endpoints over the LifeStyles US Shopify storefront - product listings, individual products, collections, search and cart state - which the store's own agent instruction
  name: LifeStyles US Storefront JSON
  slug: lifestyles-us-storefront-json
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/lifestyles-healthcare/security/lifestyles-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifestyles-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifestyles.com
- group: docs
  title: ''
  type: Documentation
  url: https://lifestyles.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/lifestyles-healthcare/llms/lifestyles-healthcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifestyles-healthcare-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifestyles-healthcare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lifestyles-healthcare/mcp/lifestyles-healthcare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lifestyles-healthcare-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lifestyles-healthcare/well-known/lifestyles-healthcare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifestyles-healthcare-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lifestyles-healthcare/authentication/lifestyles-healthcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lifestyles-healthcare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lifestyles-healthcare/scopes/lifestyles-healthcare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lifestyles-healthcare-scopes.yml
- group: design
  href: https://artifacts.apis.io/lifestyles-healthcare/conventions/lifestyles-healthcare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lifestyles-healthcare-conventions.yml
- group: design
  href: https://artifacts.apis.io/lifestyles-healthcare/errors/lifestyles-healthcare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifestyles-healthcare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lifestyles-healthcare/conformance/lifestyles-healthcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifestyles-healthcare-conformance.yml
- group: design
  href: https://artifacts.apis.io/lifestyles-healthcare/lifecycle/lifestyles-healthcare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lifestyles-healthcare-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://lifestyles.com/blogs/sexual-health-safe-sex
- group: operate
  title: ''
  type: Support
  url: https://lifestyles.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lifestyles.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifestyles.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/lifestyles-healthcare/terms/lifestyles-healthcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lifestyles-healthcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lifestyles-healthcare/privacy/lifestyles-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lifestyles-healthcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lifestyles-healthcare/eligibility/lifestyles-healthcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lifestyles-healthcare-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lifestyles-healthcare/data-license/lifestyles-healthcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lifestyles-healthcare-data-license.yml
created: '2026-07-17'
description: 'LifeStyles Healthcare Pte Ltd is a global sexual wellness company that owns the LifeStyles condom and personal lubricant brands, tracing its origin to the condom business founded by Eric Ansell in Richmond, Australia in 1905. The company sells a broad range of latex and non-latex condoms, personal lubricants, and pleasure products across North American and international markets, and holds the LifeStyles trademarks and intellectual property across multiple jurisdictions. Its North American direct-to-consumer storefront at lifestyles.com runs on Shopify and exposes a genuinely agent-native commerce surface: a published llms.txt and agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live UCP shopping MCP endpoint for agent-driven catalog search, cart and checkout, and Shopify Customer Accounts OpenID Connect for buyer-scoped access. There is no traditional developer portal or first-party REST API program.'
image: https://cdn.shopify.com/s/files/1/0610/3810/0706/files/lifestyles-logo_726b0e33-aa28-4543-ac4a-34ce08153d2a.png
layout: provider
mcp_servers:
- description: LifeStyles US operates a live Universal Commerce Protocol (UCP) shopping MCP endpoint for agent-driven commerce over its Shopify storefront. The endpoint was probed on 2026-07-19 and responded to JSON
  name: LifeStyles Healthcare MCP Server
  slug: lifestyles-us-ucp
modified: '2026-07-19'
name: LifeStyles Healthcare
nav: Providers
network: true
overview: 'LifeStyles Healthcare is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Sexual Wellness, Consumer Packaged Goods, and E-Commerce.


  LifeStyles Healthcare''s developer surface includes documentation, authentication, engineering blog, support, and 17 more developer resources.'
random_paper: 18
scopes:
- name: LifeStyles Healthcare Scopes
  scope_count: 4
  slug: lifestyles-healthcare-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.62
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 23.6
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifestyles-healthcare/lifestyles-healthcare-2026-08-07T171647.png
security:
- kind: authentication
  name: LifeStyles Healthcare Authentication
  slug: lifestyles-healthcare-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LifeStyles Healthcare Domain Security
  slug: lifestyles-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lifestyles-healthcare
tags:
- Company
- Healthcare
- Sexual Wellness
- Consumer Packaged Goods
- E-Commerce
- Agentic Commerce
- MCP
- Shopify
- Retail
website: https://lifestyles.com
---
