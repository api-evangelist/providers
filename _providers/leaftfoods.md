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
api_count: 2
apis:
- description: The agent-facing commerce API for the Leaft Foods storefront. The store implements the Universal Commerce Protocol (ucp.dev) natively through Shopify, exposing a UCP merchant profile at /.well-known/u
  name: Leaft Foods Universal Commerce Protocol (UCP) API
  slug: ucp-commerce
- description: The agent-facing commerce API for leaftblade.com, the direct-to-consumer storefront for the Leaft Blade protein beverage and a second Shopify shop operated by Leaft Foods (shop leaft-lightgrove.myshop
  name: Leaft Blade Universal Commerce Protocol (UCP) API
  slug: leaftblade-ucp-commerce
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/leaftfoods/security/leaftfoods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaftfoods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leaftfoods.com/
- group: company
  title: ''
  type: Blog
  url: https://www.leaftfoods.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leaftfoods.com/blogs/news.atom
- group: operate
  title: ''
  type: Support
  url: https://www.leaftfoods.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.leaftfoods.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leaftfoods.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://nz.linkedin.com/company/leaft-foods
- group: design
  href: https://artifacts.apis.io/leaftfoods/lifecycle/leaftfoods-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leaftfoods-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/leaftfoods/terms/leaftfoods-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leaftfoods-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leaftfoods/privacy/leaftfoods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaftfoods-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leaftfoods/eligibility/leaftfoods-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leaftfoods-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leaftfoods/ai-preferences/leaftfoods-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leaftfoods-ai-preferences.yml
created: '2026-07-17'
description: Leaft Foods is a New Zealand food-technology company, founded in 2019 by John Penno and Maury Leyland Penno and headquartered in Rolleston in the Selwyn district near Christchurch, that extracts Rubisco — the protein that drives photosynthesis and the most abundant protein on Earth — from green leafy crops such as lucerne. Its proprietary platform turns leaves into a neutral-tasting, highly digestible protein sold as the Leaft Blade consumer beverage, as a Rubisco protein isolate ingredient for food manufacturers, and as an Alfalfa Protein Concentrate for pet nutrition. The company raised a US$15M Series A led by Khosla Ventures. Its digital surface is a Shopify storefront that publishes a real agent-facing commerce API — a Universal Commerce Protocol (UCP) discovery document, an MCP endpoint for catalog, cart and checkout, an llms.txt / agents.md agent instruction set, and OpenID Connect discovery for customer accounts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leaftfoods.png
layout: provider
mcp_servers:
- description: Leaft Foods runs a live, publicly addressable MCP server as part of its Shopify-native Universal Commerce Protocol (UCP) implementation. Agents discover it from /.well-known/ucp and call it over JSON-
  name: Leaft Foods UCP MCP Server
  slug: leaft-foods-ucp-mcp-server
- description: The second live UCP MCP server operated by Leaft Foods, serving the direct-to-consumer Leaft Blade storefront at leaftblade.com (Shopify shop leaft-lightgrove.myshopify.com). Unlike the corporate stor
  name: Leaft Blade UCP MCP Server
  slug: leaft-blade-ucp-mcp-server
modified: '2026-07-19'
name: Leaft Foods
nav: Providers
network: true
overview: 'Leaft Foods is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, AgTech, Alternative Protein, and Ingredients.


  Leaft Foods'' developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 23
scopes:
- name: Leaft Foods Scopes
  scope_count: 4
  slug: leaftfoods-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 25.5
  provenance:
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/leaftfoods/leaftfoods-2026-08-07T171513.png
security:
- kind: authentication
  name: Leaft Foods Authentication
  slug: leaftfoods-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Leaft Foods Domain Security
  slug: leaftfoods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: leaftfoods-agent-purchase
  slug: leaftfoods-agent-purchase
  url: https://artifacts.apis.io/leaftfoods/skills/leaftfoods-agent-purchase.md
- name: leaftfoods-catalog-browse
  slug: leaftfoods-catalog-browse
  url: https://artifacts.apis.io/leaftfoods/skills/leaftfoods-catalog-browse.md
slug: leaftfoods
tags:
- Company
- Food
- AgTech
- Alternative Protein
- Ingredients
- Pet Nutrition
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- New Zealand
website: https://www.leaftfoods.com/
---
