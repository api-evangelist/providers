---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dukaan/security/dukaan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dukaan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydukaan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mydukaan.io/
- group: operate
  title: ''
  type: Support
  url: https://help.mydukaan.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.mydukaan.io/
- group: company
  title: ''
  type: Blog
  url: https://mydukaan.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mydukaan.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.mydukaan.io/signup
- group: start
  title: ''
  type: Login
  url: https://web.mydukaan.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mydukaan.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydukaan.io/privacy
- group: agent
  href: https://artifacts.apis.io/dukaan/llms/dukaan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dukaan-llms.txt
- group: build
  href: https://artifacts.apis.io/dukaan/packages/dukaan-packages.yml
  title: ''
  type: Packages
  url: packages/dukaan-packages.yml
- group: build
  href: https://artifacts.apis.io/dukaan/packages/dukaan-packages.yml
  title: ''
  type: SDKs
  url: packages/dukaan-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TeamDukaan
- group: commercial
  href: https://artifacts.apis.io/dukaan/terms/dukaan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dukaan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dukaan/privacy/dukaan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dukaan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dukaan/eligibility/dukaan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dukaan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dukaan/ai-preferences/dukaan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dukaan-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teamdukaan/uncloud-skill
created: '2026-07-17'
description: 'Dukaan is an enterprise e-commerce platform, built by Growthpond Technology Private Limited (India), that lets businesses launch and run online stores without code. The platform bundles a store builder with curated themes, catalog and order management, pan-India logistics via Dukaan Delivery, payments, and an extendable plugin ecosystem. Dukaan''s public developer surface is its Themes platform: a documented theming system (docs.mydukaan.io) built on HTML, CSS, JavaScript, and the Nunjucks templating language, with a "Dukaan Data" store-object model, "Dukaan Functions", and first-party plugins (wishlist, countdown timer, product scarcity). Dukaan does not publish a public REST/OpenAPI programmatic API; its extensibility is theme- and plugin-oriented rather than API-first. Added to the API Evangelist network from the Lightspeed Venture Partners portfolio.'
image: https://mydukaan.io/images/og-images/og-selling-online.jpg
layout: provider
modified: '2026-07-18'
name: Dukaan
nav: Providers
network: true
overview: 'Dukaan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Online Store, Store Builder, and Retail.


  Dukaan''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dukaan/dukaan-2026-07-25T212457.png
security:
- kind: domain-security
  name: Dukaan Domain Security
  slug: dukaan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dukaan
tags:
- Company
- E-Commerce
- Online Store
- Store Builder
- Retail
- Themes
- Templating
- Plugins
- Logistics
- India
website: https://mydukaan.io/
---
