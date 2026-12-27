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
    dynamic_client_registration: false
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Blue Origin Shop storefront exposes an anonymous Model Context Protocol endpoint at https://shop.blueorigin.com/api/mcp. A live tools/list returned five tools with full JSON Schema draft 2020-12 i
  name: Blue Origin Shop MCP Server
  slug: blue-origin-shop-mcp-server
- description: 'The read-only JSON surface of the Blue Origin Shop Shopify storefront, documented by the store''s own llms.txt/agents.md: GET /products.json and GET /collections/{handle}/products.json return the produ'
  name: Blue Origin Shop Storefront JSON
  slug: blue-origin-shop-storefront-json
- description: payloads.blueorigin.com is Blue Origin's customer portal for payload customers, running on Salesforce Experience Cloud. Blue Origin publishes no documentation or machine-readable description for it, b
  name: Blue Origin Customer Portal (Payloads) Platform API
  slug: blue-origin-customer-portal-payloads-platform-api
- description: bodp.blueorigin.com is the Blue Origin Data Portal, a second Salesforce Experience Cloud community on the same Salesforce org as the payloads customer portal. Like that portal it publishes no document
  name: Blue Origin Data Portal (BODP) Platform API
  slug: blue-origin-data-portal-bodp-platform-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.blueorigin.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/blue-origin-stock
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlueOrigin
- group: company
  title: ''
  type: Blog
  url: https://www.blueorigin.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.blueorigin.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueorigin.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueorigin.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://shop.blueorigin.com/account/register
- group: agent
  href: https://artifacts.apis.io/blue-origin/mcp/blue-origin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blue-origin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blue-origin/llms/blue-origin-shop-llms.txt
  title: Blue Origin Shop llms.txt (verbatim)
  type: LLMsTxt
  url: llms/blue-origin-shop-llms.txt
- group: agent
  href: https://artifacts.apis.io/blue-origin/llms/blue-origin-llms.txt
  title: Blue Origin network llms.txt (generated)
  type: LLMsTxt
  url: llms/blue-origin-llms.txt
- group: agent
  href: https://artifacts.apis.io/blue-origin/well-known/blue-origin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blue-origin-well-known.yml
- group: other
  href: https://artifacts.apis.io/blue-origin/well-known/blue-origin-shop-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/blue-origin-shop-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/blue-origin/authentication/blue-origin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blue-origin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blue-origin/scopes/blue-origin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blue-origin-scopes.yml
- group: design
  href: https://artifacts.apis.io/blue-origin/conventions/blue-origin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blue-origin-conventions.yml
- group: design
  href: https://artifacts.apis.io/blue-origin/errors/blue-origin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blue-origin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blue-origin/lifecycle/blue-origin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blue-origin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blue-origin/conformance/blue-origin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blue-origin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/blue-origin/security/blue-origin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-origin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blue-origin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/blue-origin/terms/blue-origin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-origin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-origin/privacy/blue-origin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-origin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-origin/eligibility/blue-origin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-origin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-origin/ai-preferences/blue-origin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-origin-ai-preferences.yml
created: '2026-08-02'
description: Blue Origin is an American private aerospace manufacturer and spaceflight services company founded in 2000 by Jeff Bezos and headquartered in Kent, Washington. It builds and flies the reusable New Shepard suborbital vehicle, the heavy-lift New Glenn orbital launch vehicle, the BE-3 and BE-4 rocket engines, the Blue Moon lunar lander and the Blue Ring orbital transfer vehicle, and it owns Honeybee Robotics. Blue Origin publishes no public developer portal, no API documentation and no machine-readable API description for any of its space products; customer, payload and supplier relationships run through authenticated portals — payloads.blueorigin.com and bodp.blueorigin.com on Salesforce Experience Cloud, and supplierportal.blueorigin.com on AWS GovCloud. The only genuinely agent-addressable surface on a blueorigin.com host is the Blue Origin Shop, a Shopify storefront that publishes a real llms.txt and agents.md, a Universal Commerce Protocol (UCP) merchant profile, RFC 9728
  protected-resource metadata, and an anonymous MCP server at /api/mcp exposing five tools. The corporate site itself sits behind a Vercel Security Checkpoint that answers HTTP 429 to every non-browser request, including /robots.txt.
image: https://shop.blueorigin.com/cdn/shop/files/shoplogo_28118316-c90f-44eb-b740-03b5c523988d.png?v=1645467696
layout: provider
mcp_servers:
- description: Remote MCP server at shop.blueorigin.com over HTTP; 5 tools listed.
  name: Blue Origin MCP Server
  slug: blue-origin-shop
modified: '2026-08-02'
name: Blue Origin
nav: Providers
network: true
overview: 'Blue Origin is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Spaceflight, and Launch Services.


  Blue Origin''s developer surface includes engineering blog, signup flow, authentication, and 22 more developer resources.'
random_paper: 37
scopes:
- name: Blue Origin Scopes
  scope_count: 38
  slug: blue-origin-scopes
  summary_line: 38 scopes · authorizationCode
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 20.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.5
    discoverability: 80.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-origin/blue-origin-2026-10-11T183831.png
security:
- kind: authentication
  name: Blue Origin Authentication
  slug: blue-origin-authentication
  summary_line: oauth2/openIdConnect/none · 3 schemes
- kind: domain-security
  name: Blue Origin Domain Security
  slug: blue-origin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Build a Blue Origin Shop cart and hand off to buyer-approved checkout
  slug: blue-origin-shop-build-cart-and-checkout
  url: https://artifacts.apis.io/blue-origin/skills/blue-origin-shop-build-cart-and-checkout.md
- name: Find Blue Origin Shop products and answer store questions
  slug: blue-origin-shop-find-products
  url: https://artifacts.apis.io/blue-origin/skills/blue-origin-shop-find-products.md
slug: blue-origin
tags:
- Company
- Aerospace
- Space
- Spaceflight
- Launch Services
- Satellite
- Rocket Engines
- Defense
- Manufacturing
- E-Commerce
- MCP
website: https://www.blueorigin.com/
---
