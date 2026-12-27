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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-gated API for onboarded Meesho suppliers and integration partners to sync catalog and inventory, fetch and update orders, retrieve shipping labels, and process returns/RTO. Credentials (client
  name: Meesho Supplier / Order-Management API
  slug: meesho-supplier-order-management-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://meesho.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://supplier.meesho.com
- group: start
  title: ''
  type: SignUp
  url: https://supplier.meesho.com/panel/v3/new/root/login
- group: operate
  title: ''
  type: Support
  url: https://help.meesho.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://supplier.meesho.com/learning-hub
- group: company
  title: ''
  type: Blog
  url: https://www.meesho.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meesho
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/meesho
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meesho.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meesho.com/legal/terms-conditions
- group: company
  title: ''
  type: Careers
  url: https://www.meesho.io
- group: auth
  href: https://artifacts.apis.io/meesho/authentication/meesho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meesho-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meesho/security/meesho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meesho-domain-security.yml
created: '2026-07-17'
description: Meesho is one of India's largest online marketplaces, pioneering low-cost social commerce for Bharat (tier-2/3 towns and beyond). It connects lakhs of small and mid-sized suppliers directly with hundreds of millions of value- conscious buyers on a zero-commission model, spanning fashion, home, kitchen, electronics accessories and general merchandise. Suppliers list catalog, manage inventory, fulfil and ship orders, and reconcile returns/RTO through the Meesho Supplier Panel (supplier.meesho.com) and, for integrators, a partner-gated Supplier / Order-Management API (production host merchant.meesho.com; test host merchant.meeshotest.in) authenticated with Meesho-issued signed request headers rather than a public self-service developer program. Meesho is backed by Prosus Ventures, SoftBank Vision Fund and Y Combinator.
image: https://www.meesho.com/assets/svgicons/meeshoLogo.svg
layout: provider
modified: '2026-07-20'
name: Meesho
nav: Providers
network: true
overview: 'Meesho is listed with 1 API on the [APIs.io](https://apis.io/) network: Supplier / Order-Management API. Tagged areas include Company, Marketplace, E-Commerce, Social Commerce, and Retail.


  Meesho''s developer surface includes signup flow, support, engineering blog, authentication, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meesho/meesho-2026-08-07T172419.png
security:
- kind: authentication
  name: Meesho Authentication
  slug: meesho-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Meesho Domain Security
  slug: meesho-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meesho
tags:
- Company
- Marketplace
- E-Commerce
- Social Commerce
- Retail
- India
- Suppliers
website: https://meesho.com
---
