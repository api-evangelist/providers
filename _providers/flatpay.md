---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flatpay provides payment processing APIs integrated via the Frisbii (Billwerk+) platform; public developer documentation is not provided.
  name: Flatpay API
  slug: flatpay-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/flatpay/hosts/flatpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flatpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/flatpay/vendors/flatpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flatpay-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.flatpay.com/de/lexikon/webhook
- group: company
  title: ''
  type: Newsroom
  url: https://www.flatpay.com/press/flatpay-storms-into-italy
- group: docs
  title: ''
  type: Documentation
  url: https://help.flatpay.com/
- group: company
  title: ''
  type: Website
  url: https://www.flatpay.com/
- group: operate
  title: ''
  type: Support
  url: https://www.flatpay.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.flatpay.com/en/support/solutions
- group: company
  title: ''
  type: Blog
  url: https://www.flatpay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flatpay.com/pricing
- group: start
  title: ''
  type: Login
  url: https://portal.flatpay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flatpay.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flatpay.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FLATPAY-DK
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flatpay.com/
- group: auth
  title: ''
  type: Security
  url: https://flatpay.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/flatpay/well-known/flatpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flatpay-security.txt
- group: agent
  href: https://artifacts.apis.io/flatpay/well-known/flatpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flatpay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flatpay/security/flatpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flatpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flatpay/security/flatpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatpay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flatpay/llms/flatpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flatpay-llms.txt
- group: design
  href: https://artifacts.apis.io/flatpay/lifecycle/flatpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flatpay-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/flatpay/plans/flatpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flatpay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flatpay/rate-limits/flatpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flatpay-rate-limits.yml
coverage:
  checked: '2026-08-16'
  detail: Flatpay ships no developer program of its own — api.flatpay.com and developer.flatpay.com do not resolve, the 1,554-URL sitemap contains no /developers, /docs or /api path, and the help center's webshop-integration articles hand merchants an emailed API key and link out to Frisbii's billwerk.plus plugin pages, because Flatpay Online runs on the Frisbii (Billwerk+) platform operated by a different company.
  evidence:
  - status: 0
    url: https://api.flatpay.com/
  - status: 404
    url: https://www.flatpay.com/openapi.json
  - status: 200
    url: https://www.flatpay.com/sitemap.xml
  - status: 200
    url: https://help.flatpay.com/en/support/solutions
  - status: 200
    url: https://www.flatpay.com/.well-known/security.txt
  - status: 200
    url: https://www.flatpay.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: 'Flatpay is a Copenhagen-headquartered payments company founded in 2022 that sells card acceptance to small and medium-sized European merchants on a single flat per-transaction rate with no monthly subscription. Its product line is a PAX card terminal, an all-in-one point-of-sale system, an online payment solution for webshops built on the Frisbii (Billwerk+) platform, and Flatpay Capital merchant financing. The company operates in Denmark, Finland, Germany, Italy, France, the Netherlands and the United Kingdom, serves roughly 70,000 merchants, and reached unicorn valuation in 2025. Flatpay publishes no public developer portal, API reference or machine-readable specification: webshop integration is delivered through Frisbii+ Pay plugins and a merchant-issued API key for the Frisbii gateway, which is operated by a different company.'
image: https://cdn.prod.website-files.com/675c2b1d9cefa24db1fdcafc/681a7a4079e0bf9e26fad636_en-open-graph-main-all-products.jpg
layout: provider
modified: '2026-08-16'
name: Flatpay
nav: Providers
network: true
overview: 'Flatpay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Point-of-Sale, Payment Terminals, and Merchant Acquiring.


  Flatpay''s developer surface includes documentation, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Flatpay Plans Pricing
  plan_count: 4
  slug: flatpay-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Flatpay Rate Limits
  slug: flatpay-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 76.8
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 28.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flatpay/flatpay-2026-09-02T145522.png
security:
- kind: domain-security
  name: Flatpay Domain Security
  slug: flatpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flatpay Vulnerability Disclosure
  slug: flatpay-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flatpay
tags:
- Company
- Payments
- Point-of-Sale
- Payment Terminals
- Merchant Acquiring
- Fintech
- Online Payments
- Denmark
- Europe
- Small Business
website: https://www.flatpay.com/
---
