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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.koro.com/bede/blog
- group: company
  title: ''
  type: Website
  url: https://www.koro.com/
- group: company
  title: ''
  type: Website
  url: https://www.korodrogerie.de/
- group: operate
  title: ''
  type: Support
  url: https://help.koro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KoRoHandelsGmbH
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koro.com/bede/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koro.com/bede/datenschutz
- group: start
  title: ''
  type: SignUp
  url: https://www.koro.com/account
- group: build
  href: https://artifacts.apis.io/koro/packages/koro-packages.yml
  title: ''
  type: Packages
  url: packages/koro-packages.yml
- group: agent
  href: https://artifacts.apis.io/koro/well-known/koro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/koro/llms/koro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koro-llms.txt
- group: auth
  href: https://artifacts.apis.io/koro/security/koro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koro-domain-security.yml
- group: other
  href: https://artifacts.apis.io/koro/privacy/koro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koro-privacy-policy.yml
created: '2026-07-17'
description: KoRo (KoRo Handels GmbH) is a Berlin-based direct-to-consumer food retailer that sells nuts, dried fruit, nut butters, snacks, protein products, baking ingredients and drugstore goods in bulk packaging at wholesale-style prices, shipping across Europe from country storefronts in Germany (korodrogerie.de), Austria, Switzerland, France, Italy and the Benelux/EU shop at koro.com. Founded in 2014 and backed by HV Capital and Partech, KoRo runs a headless commerce stack — a Shopware 6 backend fronted by a Nuxt storefront deployed on Vercel — and publishes its engineering work as open source through the KoRoHandelsGmbH GitHub organization, including a Nitro-based Shopware Store-API proxy and several Shopware 6 build-tooling packages on npm under the @korodrogerie scope. KoRo publishes no public developer portal, no documented partner or commerce API, and no API specifications; its Store-API surface is internal and gated behind per-sales-channel access keys.
image: https://www.koro.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: KoRo
nav: Providers
network: true
overview: 'KoRo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Food and Beverage, and Retail.


  KoRo''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koro/koro-2026-07-25T224226.png
security:
- kind: domain-security
  name: KoRo Domain Security
  slug: koro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: koro
tags:
- Company
- Consumer
- E-Commerce
- Food and Beverage
- Retail
- Direct to Consumer
- Germany
- Shopware
- Open Source
website: https://www.koro.com/
---
