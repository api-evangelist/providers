---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of Aptera Motors' branded merchandise storefront at shop.aptera.us. It is a Model Context Protocol server (protocol 2025-06-18) answering anonymously at /api/mcp with
  name: Aptera Shop Storefront Agent Commerce API
  slug: aptera-shop-storefront-agent-commerce-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/aptera-motors/security/aptera-motors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aptera-motors-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aptera-motors/mcp/aptera-motors-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aptera-motors-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aptera-motors/well-known/aptera-motors-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aptera-motors-well-known.yml
- group: agent
  href: https://artifacts.apis.io/aptera-motors/llms/aptera-motors-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aptera-motors-shop-llms.txt
- group: agent
  href: https://artifacts.apis.io/aptera-motors/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aptera-motors/authentication/aptera-motors-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aptera-motors-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aptera-motors/scopes/aptera-motors-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aptera-motors-scopes.yml
- group: design
  href: https://artifacts.apis.io/aptera-motors/conventions/aptera-motors-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aptera-motors-conventions.yml
- group: design
  href: https://artifacts.apis.io/aptera-motors/conformance/aptera-motors-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aptera-motors-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://aptera.us/
- group: company
  title: ''
  type: Blog
  url: https://aptera.us/updates/
- group: company
  title: ''
  type: BlogRSS
  url: https://aptera.us/updates/feed/
- group: operate
  title: ''
  type: Support
  url: https://aptera.us/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://aptera.us/discovery-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://aptera.us/reserve/
- group: start
  title: ''
  type: SignUp
  url: https://aptera.us/reserve/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aptera.us/terms-of-service/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://aptera.us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aptera.us/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://aptera.us/careers/
- group: company
  title: ''
  type: PressRoom
  url: https://aptera.us/media-room/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.aptera.us/
- group: other
  title: ''
  type: Store
  url: https://shop.aptera.us/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/aptera-motors_stock/
- group: commercial
  href: https://artifacts.apis.io/aptera-motors/terms/aptera-motors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aptera-motors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aptera-motors/privacy/aptera-motors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aptera-motors-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aptera-motors/eligibility/aptera-motors-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aptera-motors-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aptera-motors/ai-preferences/aptera-motors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aptera-motors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aptera-motors/data-license/aptera-motors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aptera-motors-data-license.yml
created: '2026-08-02'
description: 'Aptera Motors Corp. (Nasdaq: SEV) is a Carlsbad, California solar electric vehicle manufacturer founded by Steve Fambro and Chris Anthony. The company builds a three-wheeled, two-seat enclosed autocycle covered in roughly 700 watts of integrated solar cells, designed to add up to 40 miles of range per day from sunlight alone and to travel up to 10,000 miles a year on free solar power, with a 400-mile battery range on the Launch Edition, over 320 MPGe efficiency, a ~2,200 lb curb weight and 0-60 mph in under six seconds. Aptera sells reservations direct to consumers through its own configurator, runs a branded Shopify merchandise storefront, and has committed to open-source driver assistance by integrating comma.ai openpilot into the vehicle. Aptera publishes no public developer program, API documentation, or machine-readable API contract as of this enrichment pass.'
image: https://i0.wp.com/aptera.us/wp-content/uploads/2026/04/website_pic_og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at shop.aptera.us.
  name: Aptera Motors MCP Server
  slug: aptera-motors-mcp-yml
modified: '2026-08-02'
name: Aptera Motors
nav: Providers
network: true
overview: 'Aptera Motors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Solar, and Manufacturing.


  Aptera Motors'' developer surface includes authentication, engineering blog, support, pricing, signup flow, and 24 more developer resources.'
random_paper: 38
scopes:
- name: Aptera Motors Scopes
  scope_count: 4
  slug: aptera-motors-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 13.2
      score: 22.3
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aptera-motors/aptera-motors-2026-08-07T161526.png
security:
- kind: authentication
  name: Aptera Motors Authentication
  slug: aptera-motors-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Aptera Motors Domain Security
  slug: aptera-motors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Search the Aptera store and build a cart
  slug: aptera-motors-shop-catalog-and-cart
  url: https://artifacts.apis.io/aptera-motors/skills/aptera-motors-shop-catalog-and-cart.md
slug: aptera-motors
tags:
- Company
- Automotive
- Electric Vehicles
- Solar
- Manufacturing
- Clean Energy
- Transportation
- Consumer Products
- Mobility
website: https://aptera.us/
---
