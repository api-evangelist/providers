---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/gullak-money/llms/gullak-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gullak-money-llms.txt
- group: other
  href: https://artifacts.apis.io/gullak-money/hosts/gullak-money-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gullak-money-hosts.yml
- group: build
  href: https://artifacts.apis.io/gullak-money/integrations/gullak-money-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gullak-money-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gullak-money/vendors/gullak-money-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gullak-money-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gullak-money/security/gullak-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gullak-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gullak.money/
- group: company
  title: ''
  type: About
  url: https://gullak.money/about/
- group: company
  title: ''
  type: Blog
  url: https://gullak.money/blog/
- group: operate
  title: ''
  type: Support
  url: https://gullak.money/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gullak.money/tandc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gullak.money/privacy/
- group: company
  title: ''
  type: Partners
  url: https://gullak.money/partner-with-gullak/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/gullak_money/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gullak-money
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gullakmoneyapp
coverage:
  checked: '2026-12-17'
  detail: gullak.money advertises no developer portal, API docs or contract (/openapi.json, /swagger.json, /api-docs, /docs and /developers all 404), and the only API host observed, api.gullak.money, is the consumer app's private backend whose root returns a JSON 400 "not operational in your area".
  evidence:
  - status: 200
    url: https://gullak.money/
  - status: 404
    url: https://gullak.money/openapi.json
  - status: 404
    url: https://gullak.money/developers
  - status: 400
    url: https://api.gullak.money/
  - status: 200
    url: https://web.gullak.money/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Gullak Money (Gullak) is an Indian savings app, operated by Finterscale Technology Private Limited in Bengaluru, that lets users buy and accumulate 24K 999 digital gold in small amounts through daily, weekly or monthly SIPs starting from ₹100, with gold held in insured vaults via bullion partner Augmont GoldTech. Users can pause or withdraw, sell gold for cash, order gold coins or redeem jewellery at partner jewellers. Backed by Y Combinator; no public developer API is advertised on its site.
image: https://assets.prod.api.gullak.money/app-images/website/GullakLogoWide.png
layout: provider
modified: '2026-12-17'
name: Gullak Money
nav: Providers
network: true
overview: 'Gullak Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Digital Gold, Savings, and Investing.


  Gullak Money''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Gullak Money Plans Pricing
  plan_count: 0
  slug: gullak-money-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Gullak Money Rate Limits
  slug: gullak-money-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gullak Money Authentication
  slug: gullak-money-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Gullak Money Domain Security
  slug: gullak-money-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gullak-money
tags:
- Company
- Fintech
- Digital Gold
- Savings
- Investing
- India
- Consumer Finance
website: https://gullak.money/
---
