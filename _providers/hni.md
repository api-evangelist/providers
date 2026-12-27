---
access_model:
  confidence: medium
  label: Open discovery, gated execution — tools/list is anonymous, tools/call needs an agent profile and a JWT
  onboarding: unknown
  pricing: free
  public: true
  source:
  - '{''url'': ''https://hearthnhome.com/api/ucp/mcp'', ''status'': 200, ''note'': ''JSON-RPC tools/list returned all 13 tools with full inputSchemas and no Authorization header; tools/call on the same endpoint returned -32000 AuthenticationRequired (a Shopify agent JWT) and -32001 invalid_profile_url (a fetchable meta.ucp-agent.profile URI) — discovery is open, execution is gated (probed 2026-09-13)''}'
  - '{''url'': ''https://www.hni.com'', ''status'': 301, ''note'': ''the previously recorded website hni.com 301s to acrisure.com/midwest — that is HNI Risk Services / Acrisure Midwest, a DIFFERENT company; HNI Corporation is www.hnicorp.com (probed 2026-09-13, roadmap#169)''}'
  trial: false
  try_now: true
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Hearth & Home Technologies storefront implements the Universal Commerce Protocol (UCP) over an anonymous Model Context Protocol endpoint. A tools/list probe on 2026-09-13 returned 13 tools — searc
  name: Hearth & Home Technologies Agent Commerce (UCP/MCP)
  slug: hearth-home-agent-commerce
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hnicorp.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.hnicorp.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hni-corporation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hnicorp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hnicorp.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/hni/security/hni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hni-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hni/well-known/hni-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hni-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hni/llms/hni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hni-llms.txt
- group: design
  href: https://artifacts.apis.io/hni/conformance/hni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hni-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hni/authentication/hni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hni-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hni/scopes/hni-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hni-scopes.yml
- group: design
  href: https://artifacts.apis.io/hni/conventions/hni-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hni-conventions.yml
- group: design
  href: https://artifacts.apis.io/hni/conventions/hni-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hni-conventions.yml
- group: design
  href: https://artifacts.apis.io/hni/lifecycle/hni-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hni-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hni/rate-limits/hni-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hni-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hni/plans/hni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hni-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hni/packages/hni-packages.yml
  title: ''
  type: Packages
  url: packages/hni-packages.yml
- group: design
  href: https://artifacts.apis.io/hni/errors/hni-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hni-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hni/data-model/hni-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hni-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hni/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hni/mcp/hni-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hni-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/hni/terms/hni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hni/privacy/hni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hni/eligibility/hni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hni-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hni/ai-preferences/hni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hni-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hni/data-license/hni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hni-data-license.yml
created: '2026-04-28'
description: 'HNI Corporation (NYSE: HNI) is a manufacturer founded in 1944 and headquartered in Muscatine, Iowa, built around two operating segments. Workplace Furnishings makes office seating, desks, storage, tables, panel systems and ancillary furnishings sold through independent dealers under the HON, Allsteel, Gunlocke, HBF and Kimball International brands. Residential Building Products is the hearth business, operated by Hearth & Home Technologies under the Heatilator, Heat & Glo, Majestic, Monessen, Quadra-Fire, Harman, SimpliFire and PelPro brands. HNI publishes no developer portal, REST API or OpenAPI for either segment. Its one public machine-readable surface is the agent-commerce stack on the Hearth & Home Technologies storefront at hearthnhome.com, which serves an llms.txt, a Universal Commerce Protocol merchant profile and an anonymous MCP endpoint exposing 13 catalog, cart and checkout tools.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hni.png
layout: provider
mcp_servers:
- description: Remote MCP server at hearthnhome.com requiring OAuth; 13 tools listed.
  name: Hearth & Home Technologies Agent Commerce MCP Server
  slug: hearth-home-technologies-agent-commerce-mcp-server
modified: '2026-10-06'
name: HNI
nav: Providers
network: true
overview: 'HNI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Manufacturing, Office Furniture, Workplace, and Building Products.


  HNI''s developer surface includes authentication and 25 more developer resources.'
plans:
- name: HNI Plans Pricing
  plan_count: 0
  slug: hni-plans-pricing
press:
- date: ''
  title: The companies have closed on the acquisition deal, HNI ...
  url: https://www.facebook.com/woodtv/posts/the-companies-have-closed-on-the-acquisition-deal-hni-announced-today/1362395972586911/
- date: ''
  title: HNI signals fifth year of double-digit EPS growth with $120 ...
  url: https://seekingalpha.com/news/4557045-hni-signals-fifth-year-of-double-digit-eps-growth-with-120m-synergy-target-following
- date: ''
  title: HNI Corporation
  url: https://www.hnicorp.com/
- date: ''
  title: HNI to purchase Steelcase Inc., HNI's headquarters ...
  url: https://www.kwqc.com/2025/08/04/hni-purchase-steelcase-inc-hnis-headquarters-remain-muscatine/
- date: ''
  title: HNI) 2026 proxy details Steelcase deal, pay and ESG
  url: https://www.stocktitan.net/sec-filings/HNI/def-14a-hni-corp-definitive-proxy-statement-3603a98d9fc3.html
random_paper: 39
rate_limits:
- limit_count: 0
  name: HNI Rate Limits
  slug: hni-rate-limits
scopes:
- name: HNI Scopes
  scope_count: 4
  slug: hni-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hni/hni-2026-06-20T182807.png
security:
- kind: authentication
  name: HNI Authentication
  slug: hni-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: HNI Domain Security
  slug: hni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hni-agent-purchase
  slug: hni-agent-purchase
  url: https://artifacts.apis.io/hni/skills/hni-agent-purchase.md
- name: hni-catalog-search
  slug: hni-catalog-search
  url: https://artifacts.apis.io/hni/skills/hni-catalog-search.md
slug: hni
tags:
- Fortune 1000
- Manufacturing
- Office Furniture
- Workplace
- Building Products
- Hearth
- Retail
- E-Commerce
- Agentic Commerce
- MCP
website: https://www.hnicorp.com
---
