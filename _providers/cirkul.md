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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface Cirkul serves from its own drinkcirkul.com host. It comprises an anonymous Model Context Protocol (MCP) server at /api/mcp exposing five tools with real JSON Schema i
  name: Cirkul Storefront Agent API
  slug: storefront-agent-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://drinkcirkul.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cirkul_stock/
- group: company
  title: ''
  type: About
  url: https://drinkcirkul.com/pages/about
- group: docs
  title: ''
  type: Documentation
  url: https://drinkcirkul.com/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://drinkcirkul.com/pages/getting-started
- group: operate
  title: ''
  type: Support
  url: https://drinkcirkul.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://drinkcirkul.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://drinkcirkul.com/blogs/cirkular
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drinkcirkul
- group: commercial
  title: ''
  type: Pricing
  url: https://drinkcirkul.com/pages/plans
- group: start
  title: ''
  type: SignUp
  url: https://drinkcirkul.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkcirkul.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkcirkul.com/policies/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://drinkcirkul.com/pages/careers
- group: other
  title: ''
  type: StoreLocator
  url: https://drinkcirkul.com/pages/store-locator
- group: other
  title: ''
  type: Sustainability
  url: https://drinkcirkul.com/pages/recycling
- group: agent
  href: https://artifacts.apis.io/cirkul/mcp/cirkul-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cirkul-mcp.yml
- group: build
  href: https://artifacts.apis.io/cirkul/mcp/cirkul-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cirkul-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cirkul/llms/cirkul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cirkul-llms.txt
- group: agent
  href: https://artifacts.apis.io/cirkul/well-known/cirkul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cirkul-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cirkul/authentication/cirkul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cirkul-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cirkul/scopes/cirkul-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cirkul-scopes.yml
- group: design
  href: https://artifacts.apis.io/cirkul/conformance/cirkul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cirkul-conformance.yml
- group: design
  href: https://artifacts.apis.io/cirkul/errors/cirkul-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cirkul-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cirkul/conventions/cirkul-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cirkul-conventions.yml
- group: design
  href: https://artifacts.apis.io/cirkul/lifecycle/cirkul-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cirkul-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cirkul/security/cirkul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cirkul-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cirkul/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cirkul/terms/cirkul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cirkul-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cirkul/privacy/cirkul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cirkul-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cirkul/eligibility/cirkul-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cirkul-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cirkul/ai-preferences/cirkul-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cirkul-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cirkul/data-license/cirkul-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cirkul-data-license.yml
created: '2026-08-02'
description: 'Cirkul, Inc. is a Tampa, Florida direct-to-consumer beverage company founded in 2016 by Garrett Waggoner and Andy Gay. Cirkul sells a reusable bottle system paired with patented flavor cartridges — called Sips — that sit in the bottle lid behind a dial, letting a drinker adjust flavor intensity without pre-mixing. The cartridge lines include LifeSip, FitSip and GoSip, covering more than 100 zero-sugar, zero-calorie flavors spanning fruit blends, iced teas, iced coffees and caffeinated and electrolyte formulations. Cirkul does not publish a general-purpose developer API or an OpenAPI definition; its machine-readable surface is an agent-commerce one, served from its own drinkcirkul.com Shopify storefront: an anonymous Model Context Protocol server at /api/mcp, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a UCP shopping MCP endpoint at /api/ucp/mcp, published agent instructions at /agents.md and /llms.txt, and OAuth 2.0 / OpenID Connect discovery for
  the Shopify Customer Account API.'
image: https://drinkcirkul.com/cdn/shop/files/MRKTG_0108_25_Meta_Data_Image_Update-You-got-CirkulArtboard_1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at drinkcirkul.com; 5 tools listed.
  name: Cirkul MCP Server
  slug: cirkul-mcp-yml
modified: '2026-08-02'
name: Cirkul
nav: Providers
network: true
overview: 'Cirkul is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Consumer Packaged Goods, Direct to Consumer, and E-Commerce.


  Cirkul''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, authentication, and 26 more developer resources.'
random_paper: 10
scopes:
- name: Cirkul Scopes
  scope_count: 4
  slug: cirkul-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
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
    developer_ergonomics: 41.3
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/cirkul/cirkul-2026-08-07T163427.png
security:
- kind: authentication
  name: Cirkul Authentication
  slug: cirkul-authentication
  summary_line: none/oauth2/openIdConnect/ucp-agent-profile · 4 schemes
- kind: domain-security
  name: Cirkul Domain Security
  slug: cirkul-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Build a Cirkul cart and hand off for buyer approval
  slug: cirkul-build-cart
  url: https://artifacts.apis.io/cirkul/skills/cirkul-build-cart.md
- name: Find and compare Cirkul flavors and bottles
  slug: cirkul-find-flavors
  url: https://artifacts.apis.io/cirkul/skills/cirkul-find-flavors.md
slug: cirkul
tags:
- Company
- Beverages
- Consumer Packaged Goods
- Direct to Consumer
- E-Commerce
- Retail
- Subscription Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
- Hydration
website: https://drinkcirkul.com/
---
