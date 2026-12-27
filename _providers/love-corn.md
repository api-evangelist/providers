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
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/love-corn/llms/love-corn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/love-corn-llms.txt
- group: agent
  href: https://artifacts.apis.io/love-corn/well-known/love-corn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/love-corn-well-known.yml
- group: other
  href: https://artifacts.apis.io/love-corn/hosts/love-corn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/love-corn-hosts.yml
- group: other
  href: https://artifacts.apis.io/love-corn/vendors/love-corn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/love-corn-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lovecorn.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://lovecorn.com/account/login
- group: auth
  href: https://artifacts.apis.io/love-corn/security/love-corn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/love-corn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovecorn.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lovecorn.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lovecorn.com/pages/terms-conditions
- group: operate
  title: ''
  type: Contact
  url: https://lovecorn.com/pages/contact-us
coverage:
  checked: '2026-12-06'
  detail: The Love Corn website is a Shopify storefront with no publicly documented API specifications.
  evidence:
  - status: 200
    url: https://lovecorn.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Love Corn is a snack food brand offering crunchy corn snacks sold online and in stores. Their website showcases a variety of flavored corn products, a store locator, wholesale options, and brand story. Customers can purchase directly, find retail locations, and learn about the company’s values and product lineup.
image: https://lovecorn.com/cdn/shop/files/LOVECORN-WholeFoods-380x210-Logo_1200x.png?v=1727966595
layout: provider
modified: '2026-12-06'
name: Love Corn
nav: Providers
network: true
overview: Love Corn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Snacks, Food, Retail, E-Commerce, and Brands.
random_paper: 37
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/love-corn/love-corn-2026-12-08T225412.png
security:
- kind: domain-security
  name: Love Corn Domain Security
  slug: love-corn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: love-corn
tags:
- Snacks
- Food
- Retail
- E-Commerce
- Brands
website: https://lovecorn.com/
---
