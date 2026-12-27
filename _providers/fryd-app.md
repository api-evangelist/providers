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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Fryd shop services
  name: Fryd Shop API
  slug: fryd-shop-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fryd-app/llms/fryd-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fryd-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/fryd-app/well-known/fryd-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fryd-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fryd-app/hosts/fryd-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fryd-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fryd-app/vendors/fryd-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fryd-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fryd.app/en/terms
- group: operate
  title: ''
  type: Support
  url: https://support.fryd.app/en/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fryd.app/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fryd.app/en/press
- group: auth
  href: https://artifacts.apis.io/fryd-app/security/fryd-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fryd-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fryd.app/
coverage:
  checked: '2026-11-09'
  detail: Documentation is served via a JavaScript-rendered site with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://shop.fryd.app/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Fryd is a garden planning app and knowledge platform based in Stuttgart. Over 350,000 gardeners use Fryd for mixed‑culture planning, bed design and ecological vegetable cultivation. Founded in 2018, it offers a multilingual web portal, magazine, plant lexicon, regional guides, and a premium Super subscription with advanced features.
image: https://fryd.app/assets/images/common/fryd_logo_share.png
layout: provider
modified: '2026-11-08'
name: Fryd
nav: Providers
network: true
overview: 'Fryd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gardening, Planting, Sustainability, Community, and Premium.


  Fryd''s developer surface includes support and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fryd-app/fryd-app-2026-12-08T210932.png
security:
- kind: domain-security
  name: Fryd Domain Security
  slug: fryd-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fryd-app
tags:
- Gardening
- Planting
- Sustainability
- Community
- Premium
website: https://fryd.app/
---
