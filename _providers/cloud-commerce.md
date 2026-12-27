---
access_model:
  confidence: medium
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://fastship.co/fastship-for-business/
  - https://fastship.co/api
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The versioned REST API behind FastShip, Cloud Commerce''s cross-border e-commerce logistics platform. Discovered live at openapi.fastship.co: GET /api/v2 returns "Welcome to API Version 2.0" and POST /'
  name: FastShip Open API
  slug: fastship-open-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/cloud-commerce/llms/cloud-commerce-kollab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloud-commerce-kollab-llms.txt
- group: other
  href: https://artifacts.apis.io/cloud-commerce/hosts/cloud-commerce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloud-commerce-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloud-commerce/vendors/cloud-commerce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloud-commerce-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloud-commerce/security/cloud-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudcommerce.co
- group: agent
  href: https://artifacts.apis.io/cloud-commerce/llms/cloud-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloud-commerce-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloud-commerce/plans/cloud-commerce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloud-commerce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloud-commerce/rate-limits/cloud-commerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloud-commerce-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cloud-commerce/conventions/cloud-commerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloud-commerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloud-commerce/lifecycle/cloud-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloud-commerce-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fastship.co/
- group: operate
  title: ''
  type: Support
  url: https://fastship.co/contactus/
- group: operate
  title: ''
  type: HelpCenter
  url: https://fastship.co/help/
- group: company
  title: ''
  type: Blog
  url: https://fastship.co/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.fastship.co/joinus
- group: start
  title: ''
  type: Login
  url: https://app.fastship.co/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastship.co/privacy-policy/
- group: other
  href: https://artifacts.apis.io/cloud-commerce/privacy/cloud-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloud-commerce-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: 'FastShip''s API is live and answers anonymously at openapi.fastship.co/api/v2, but the only public route to it is a lead-capture form: fastship.co/api is a one-paragraph WordPress portfolio page titled "API & Widget", the documentation host docs.fastship.co resolves to 13.251.14.8 and then accepts no TCP connection, and the "FastShip For Business" page that markets API integration ends in a registration form with no reference, no spec and no pricing behind it.'
  evidence:
  - status: 200
    url: https://openapi.fastship.co/api/v2
  - status: 200
    url: https://fastship.co/api
  - status: 0
    url: https://docs.fastship.co/
  - status: 404
    url: https://fastship.co/docs
  - status: 404
    url: https://openapi.fastship.co/openapi.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'Cloud Commerce (CloudCommerce) is a Bangkok, Thailand-based venture tech builder helping small and medium enterprises across Southeast Asia sell globally. Backed by 500 Global (500 Startups) at the seed stage, it operates three commerce platforms: FastShip, a cross-border e-commerce logistics platform; CloudMall, an e-commerce distribution platform to build, run, and scale online marketplaces; and KOLLAB, an influencer-commerce platform connecting brands with over 100,000 KOLs across Instagram, TikTok, and Facebook. The company connects SME product data to global online marketplaces and logistics providers. FastShip runs a live versioned REST API at openapi.fastship.co and markets API integration to business accounts, but publishes no developer reference, no OpenAPI, and no SDKs: the documentation host docs.fastship.co accepts no connections and fastship.co/api is a one-paragraph marketing page. FastShip does serve a hand-authored llms.txt and a Pulsetic-hosted status page.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloud-commerce.png
layout: provider
modified: '2026-08-13'
name: Cloud Commerce
nav: Providers
network: true
overview: 'Cloud Commerce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Logistics, Marketplace, and Influencer Marketing.


  Cloud Commerce''s developer surface includes support, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: Cloud Commerce Plans Pricing
  plan_count: 0
  slug: cloud-commerce-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Cloud Commerce Rate Limits
  slug: cloud-commerce-rate-limits
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 22.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloud-commerce/cloud-commerce-2026-07-25T205652.png
security:
- kind: authentication
  name: Cloud Commerce Authentication
  slug: cloud-commerce-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloud Commerce Domain Security
  slug: cloud-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloud-commerce
tags:
- Company
- E-Commerce
- Logistics
- Marketplace
- Influencer Marketing
- Cross-Border Commerce
- Small Business
- Southeast Asia
- Shipping
- Fulfillment
- Thailand
website: https://cloudcommerce.co
---
