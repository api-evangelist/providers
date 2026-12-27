---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/bitstack/rate-limits/bitstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitstack-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitstack-app.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bitstack-app.com/en/pricing
- group: commercial
  href: https://artifacts.apis.io/bitstack/plans/bitstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitstack-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitstack-app.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitstack-app.com/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.bitstack-app.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.bitstack-app.com/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitstackapp
- group: auth
  title: ''
  type: Compliance
  url: https://www.bitstack-app.com/en/regulatory-documents-hub
- group: design
  href: https://artifacts.apis.io/bitstack/conformance/bitstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitstack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bitstack/security/bitstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitstack-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitstack/llms/bitstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitstack-llms.txt
coverage:
  checked: '2026-08-17'
  detail: Bitstack ships only a consumer iOS/Android Bitcoin savings app; api.bitstack-app.com resolves but answers a bare empty-bodied 404 on every path including its own root, and none of the 1,687 URLs in the published sitemap is a developer, docs, or API page.
  evidence:
  - status: 404
    url: https://api.bitstack-app.com/openapi.json
  - status: 404
    url: https://api.bitstack-app.com/
  - status: 404
    url: https://www.bitstack-app.com/.well-known/agent-card.json
  - status: 0
    url: https://docs.bitstack-app.com/
  - status: 200
    url: https://www.bitstack-app.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'Bitstack is a French consumer Bitcoin savings application operated by Bitstack Digital Assets SAS (Meyreuil, France), which lets retail users accumulate Bitcoin through automatic round-ups on everyday card purchases, recurring dollar-cost-averaging buys (hourly to monthly), one-off card buys from EUR 1, peer-to-peer transfers by phone number or email, a cash account with free SEPA instant transfers, and a Bitstack payment card that pays Bitcoin cashback. The company reports more than 350,000 users and over EUR 350M invested through the app. It is licensed as a Crypto-Assets Service Provider with the French Autorite des Marches Financiers (AMF) under number A2025-003 for exchange, order execution, custody and transfer of crypto-assets, and is a licensed agent of the electronic money institution Xpollens with the ACPR under number 747088. Bitstack publishes a public fee schedule and a regulatory documents hub, but ships no public developer API, developer portal, or machine-readable
  API contract of any kind: the product is delivered exclusively through its iOS and Android applications.'
image: https://cdn.prod.website-files.com/63ea3e6d2856ff83c7d77160/6710f4f300ea8bdff9e78518_favicon_bitstack.png
layout: provider
modified: '2026-08-17'
name: Bitstack
nav: Providers
network: true
overview: 'Bitstack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Bitcoin, Cryptocurrency, and Fintech.


  Bitstack''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
plans:
- name: Bitstack Plans Pricing
  plan_count: 7
  slug: bitstack-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Bitstack Rate Limits
  slug: bitstack-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 19.5
      score: 19.3
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitstack/bitstack-2026-09-02T144929.png
security:
- kind: domain-security
  name: Bitstack Domain Security
  slug: bitstack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitstack
tags:
- Company
- Blockchain
- Bitcoin
- Cryptocurrency
- Fintech
- Savings
- Consumer Finance
- Payments
- Mobile App
- France
- Europe
- Regulated
website: https://www.bitstack-app.com/
---
