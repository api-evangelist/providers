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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Agent-facing commerce API for the Beekeeper''s Naturals storefront, exposed over the Model Context Protocol as the Universal Commerce Protocol (UCP) Shopping service. The endpoint is advertised by the '
  name: Beekeeper's Naturals UCP Shopping MCP API
  slug: beekeepers-naturals-ucp-shopping-mcp
- description: 'Read-only JSON representations of the Beekeeper''s Naturals storefront catalog, documented by the store''s own agent instructions: product detail at /products/{handle}.json and collection listings at /c'
  name: Beekeeper's Naturals Storefront Product JSON
  slug: beekeepers-naturals-storefront-json
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.beekeepersnaturals.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.beekeepersnaturals.com/agents.md
- group: docs
  title: ''
  type: Documentation
  url: https://www.beekeepersnaturals.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://ucp.dev/2026-04-08/services/shopping/mcp.openrpc.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.beekeepersnaturals.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://help.beekeepersnaturals.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://www.beekeepersnaturals.com/blogs/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beekeepersnaturals.com/collections/all
- group: start
  title: ''
  type: SignUp
  url: https://www.beekeepersnaturals.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beekeepersnaturals.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beekeepersnaturals.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/beekeepers-naturals/llms/beekeepers-naturals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beekeepers-naturals-llms.txt
- group: agent
  href: https://artifacts.apis.io/beekeepers-naturals/well-known/beekeepers-naturals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beekeepers-naturals-well-known.yml
- group: agent
  href: https://artifacts.apis.io/beekeepers-naturals/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/beekeepers-naturals/authentication/beekeepers-naturals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beekeepers-naturals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beekeepers-naturals/scopes/beekeepers-naturals-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beekeepers-naturals-scopes.yml
- group: design
  href: https://artifacts.apis.io/beekeepers-naturals/conventions/beekeepers-naturals-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beekeepers-naturals-conventions.yml
- group: design
  href: https://artifacts.apis.io/beekeepers-naturals/conventions/beekeepers-naturals-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beekeepers-naturals-conventions.yml
- group: design
  href: https://artifacts.apis.io/beekeepers-naturals/errors/beekeepers-naturals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beekeepers-naturals-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beekeepers-naturals/conformance/beekeepers-naturals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beekeepers-naturals-conformance.yml
- group: design
  href: https://artifacts.apis.io/beekeepers-naturals/lifecycle/beekeepers-naturals-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beekeepers-naturals-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/beekeepers-naturals/security/beekeepers-naturals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beekeepers-naturals-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/beekeepers-naturals/terms/beekeepers-naturals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beekeepers-naturals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beekeepers-naturals/privacy/beekeepers-naturals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beekeepers-naturals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beekeepers-naturals/eligibility/beekeepers-naturals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beekeepers-naturals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beekeepers-naturals/ai-preferences/beekeepers-naturals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beekeepers-naturals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beekeepers-naturals/data-license/beekeepers-naturals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beekeepers-naturals-data-license.yml
created: '2026-08-02'
description: 'Beekeeper''s Naturals is a direct-to-consumer bee-derived wellness and supplement brand founded in 2017 by Carly Stein Kremer, selling propolis throat sprays, B.LXR royal-jelly brain fuel, superfood honey, bee pollen and kids'' immunity products through beekeepersnaturals.com and retail partners. The company has no traditional developer program, but its Shopify-hosted storefront publishes a genuine machine-readable agent surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live MCP endpoint at /api/ucp/mcp implementing the UCP Shopping service (catalog search, cart, checkout, order), an agent instruction document at /agents.md mirrored to /llms.txt, an agentic-discovery sitemap, OIDC/OAuth discovery for Shopify customer accounts, and read-only storefront product/collection JSON endpoints.'
image: https://www.beekeepersnaturals.com/cdn/shop/files/BestSeller-1200x630.webp?v=1776441784
layout: provider
mcp_servers:
- description: Remote MCP server at www.beekeepersnaturals.com over HTTP; 13 tools listed.
  name: Beekeeper's Naturals MCP Server
  slug: beekeepers-naturals-ucp-shopping
modified: '2026-08-02'
name: Beekeeper's Naturals
nav: Providers
network: true
overview: 'Beekeeper''s Naturals is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Packaged Goods, and Health and Wellness.


  Beekeeper''s Naturals'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 20 more developer resources.'
random_paper: 10
scopes:
- name: Beekeeper's Naturals Scopes
  scope_count: 4
  slug: beekeepers-naturals-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 31.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 33.5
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
screenshot: https://apis.io/screenshots/beekeepers-naturals/beekeepers-naturals-2026-08-07T162251.png
security:
- kind: authentication
  name: Beekeeper's Naturals Authentication
  slug: beekeepers-naturals-authentication
  summary_line: openIdConnect/oauth2/none · 3 schemes
- kind: domain-security
  name: Beekeeper's Naturals Domain Security
  slug: beekeepers-naturals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy a product from Beekeeper's Naturals with buyer approval
  slug: beekeepers-naturals-buy-a-product
  url: https://artifacts.apis.io/beekeepers-naturals/skills/beekeepers-naturals-buy-a-product.md
slug: beekeepers-naturals
tags:
- Company
- Retail
- E-Commerce
- Consumer Packaged Goods
- Health and Wellness
- Supplements
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
website: https://www.beekeepersnaturals.com/
---
