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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/haz/security/haz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.haz.co/
- group: company
  title: ''
  type: Blog
  url: https://www.haz.co/blog
- group: operate
  title: ''
  type: Support
  url: https://www.haz.co/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hazco.notion.site/Our-Terms-of-Service-7cc8a82cc33f4f6eabf8abc21f6f68d4
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hazco.notion.site/Our-Privacy-Policy-43c12d96dcd641a3a224c2a7387f5f71
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/gb/app/haz-see-who-has-what/id6476151413
created: '2026-07-17'
description: Haz (operated by Vend Solutions Ltd) is a London-based AI social commerce mobile app that connects friends through the things they own and makes it easier to track, buy, and sell second-hand belongings. Its proprietary receipt-reading technology scans digital purchase receipts in a user's email inbox to automatically digitize owned items in real time, removing the manual listing, photography, and description work traditionally required for resale. Users get real-time valuations of everything they own and can offer items to their social circle in a live feed, increasing the liquidity of everyday goods such as clothing and electronics. Haz launched on iOS in March 2024 and raised a $1.4M pre-seed round led by Speedinvest. It is a consumer application and does not currently publish a public API, developer portal, or SDKs.
image: https://www.haz.co/assets/images/logo.svg
layout: provider
modified: '2026-07-19'
name: Haz
nav: Providers
network: true
overview: 'Haz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Commerce, Resale, Marketplace, and Consumer.


  Haz''s developer surface includes engineering blog, support, signup flow, and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haz/haz-2026-07-25T220808.png
security:
- kind: domain-security
  name: Haz Domain Security
  slug: haz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haz
tags:
- Company
- Social Commerce
- Resale
- Marketplace
- Consumer
- Mobile App
- Artificial Intelligence
- Secondhand
- E-Commerce
website: https://www.haz.co/
---
