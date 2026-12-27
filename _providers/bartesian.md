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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of the Bartesian Shopify storefront. The store publishes a Universal Commerce Protocol merchant profile at https://bartesian.com/.well-known/ucp declaring UCP version
  name: Bartesian Commerce (UCP Shopping)
  slug: commerce
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://bartesian.com/blogs/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://bartesian.com/blogs/articles.atom
- group: auth
  href: https://artifacts.apis.io/bartesian/security/bartesian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bartesian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bartesian.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bartesian.com/agents.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bartesian
- group: operate
  title: ''
  type: Support
  url: https://bartesian.com/pages/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://bartesian.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://bartesian.com/blogs/news
- group: commercial
  title: ''
  type: Pricing
  url: https://bartesian.com/collections/cocktail-machine
- group: start
  title: ''
  type: SignUp
  url: https://bartesian.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bartesian.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bartesian.com/policies/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/
- group: commercial
  href: https://artifacts.apis.io/bartesian/terms/bartesian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bartesian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bartesian/privacy/bartesian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bartesian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bartesian/eligibility/bartesian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bartesian-eligibility.yml
created: '2026-08-06'
description: 'Bartesian is a Chicago-based consumer appliance company founded in 2014 by Ryan Close, maker of a capsule-based countertop cocktail machine that mixes bar-quality drinks on demand from a pod of bitters, juices and extracts plus the user''s own base spirit. The company launched off a Kickstarter campaign, took investment from Beam Suntory in 2016, and closed a US$20 million round led by Cleveland Avenue in 2021. It runs a razor-and-blade model selling machines and cocktail capsules direct to consumers, plus commercial placements in stadiums and airport lounges. Bartesian publishes no first-party developer program or REST API, but its Shopify storefront at bartesian.com exposes a real and unusually open agent-facing commerce surface: a published llms.txt and agents.md, a dedicated agentic-discovery sitemap, a Universal Commerce Protocol merchant profile at /.well-known/ucp, and a live MCP endpoint at /api/ucp/mcp that returns all 13 UCP Shopping tools with complete JSON Schema
  inputSchemas to an anonymous caller - gating execution, not discovery - alongside OAuth 2.0 / OpenID Connect discovery for Shopify customer accounts.'
image: https://avatars.githubusercontent.com/u/220963642?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at bartesian.com over HTTP; 13 tools listed.
  name: Bartesian MCP Server
  slug: universal-commerce
modified: '2026-10-06'
name: Bartesian
nav: Providers
network: true
overview: 'Bartesian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Products, and Appliances.


  Bartesian''s developer surface includes engineering blog, documentation, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 33
scopes:
- name: Bartesian Scopes
  scope_count: 4
  slug: bartesian-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.7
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
screenshot: https://apis.io/screenshots/bartesian/bartesian-2026-08-07T162210.png
security:
- kind: authentication
  name: Bartesian Authentication
  slug: bartesian-authentication
  summary_line: oauth2/openIdConnect/custom-header · 3 schemes
- kind: domain-security
  name: Bartesian Domain Security
  slug: bartesian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Read the Bartesian catalog without transacting
  slug: bartesian-catalog-lookup
  url: https://artifacts.apis.io/bartesian/skills/bartesian-catalog-lookup.md
- name: Shop the Bartesian catalog and complete a checkout
  slug: bartesian-shop-and-checkout
  url: https://artifacts.apis.io/bartesian/skills/bartesian-shop-and-checkout.md
slug: bartesian
tags:
- Company
- Retail
- E-Commerce
- Consumer Products
- Appliances
- Beverages
- Direct to Consumer
- Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://bartesian.com/
---
