---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- group: company
  title: ''
  type: Website
  url: https://www.prixtel.com/
- group: company
  title: ''
  type: About
  url: https://www.prixtel.com/qui-sommes-nous
- group: company
  title: ''
  type: Blog
  url: https://www.prixtel.com/decouvrir-prixtel/
- group: company
  title: ''
  type: BlogFeeds
  url: https://www.prixtel.com/decouvrir-prixtel/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.prixtel.com/decouvrir-prixtel/category/espace-presse/
- group: operate
  title: ''
  type: Support
  url: https://assistance.prixtel.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prixtel.com/forfait-mobile/
- group: start
  title: ''
  type: Login
  url: https://espaceclient.prixtel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://short.prixtel.com/cgv-cga
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pxtl.fr/docs/charte/res
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prixtel/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/prixtel
- group: auth
  href: https://artifacts.apis.io/prixtel/security/prixtel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prixtel-domain-security.yml
- group: build
  href: https://artifacts.apis.io/prixtel/packages/prixtel-packages.yml
  title: ''
  type: Packages
  url: packages/prixtel-packages.yml
- group: commercial
  href: https://artifacts.apis.io/prixtel/plans/prixtel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prixtel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prixtel/rate-limits/prixtel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prixtel-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/prixtel/llms/prixtel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prixtel-llms.txt
coverage:
  checked: '2026-08-17'
  detail: Prixtel is a retail MVNO that sells flexible mobile subscriptions to human consumers and ships software only as an end-user phone app — there is no /developpeurs, /developers, /api or /docs page, no GitHub organization (api.github.com/orgs/prixtel is 404), and zero first-party packages across nine registries; api.prixtel.com resolves to a live nginx origin that serves the mobile app but answers 404 on its root and on every spec, GraphQL, MCP and well-known path probed against it.
  evidence:
  - status: 404
    url: https://www.prixtel.com/developpeurs
  - status: 404
    url: https://www.prixtel.com/api
  - status: 404
    url: https://www.prixtel.com/llms.txt
  - status: 404
    url: https://api.prixtel.com/
  - status: 404
    url: https://api.prixtel.com/openapi.json
  - status: 404
    url: https://api.prixtel.com/graphql
  - status: 404
    url: https://api.prixtel.com/.well-known/agent-card.json
  - status: 503
    url: https://www.prixtel.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/prixtel
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Prixtel is a French mobile virtual network operator (MVNO) founded in 2004 by David Charles and headquartered in Aix-en-Provence. It is known for "forfaits flexibles" — mobile plans whose monthly price moves automatically between published tiers according to the data a subscriber actually consumed, with the ceiling known in advance — and it rides the SFR (historically also Orange) radio network rather than owning spectrum. Prixtel serves roughly 300,000 to 500,000 subscribers, reported about EUR 63.5M revenue in 2024, and was acquired by Altice France, the owner of SFR, in June 2021 for approximately EUR 415M while continuing to trade under its own brand; the Serena venture attribution that surfaced this profile is therefore a realized exit rather than a current holding. Prixtel publishes no public API, no developer portal, no SDK, no webhook catalog, and no machine-readable contract of any kind. Its only first-party software distribution is an end-user iOS/Android app for consumption
  tracking, invoices and line management; api.prixtel.com is that app's private backend and returns HTTP 404 on every probed path, including its own root.
image: https://cdn.prixtel.com/sources/prixtel/images/assets/logo-prixtel.svg
layout: provider
modified: '2026-08-17'
name: Prixtel
nav: Providers
network: true
overview: 'Prixtel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Telecommunications, Mobile, and MVNO.


  Prixtel''s developer surface includes engineering blog, support, pricing, and 14 more developer resources.'
plans:
- name: Prixtel Plans Pricing
  plan_count: 0
  slug: prixtel-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Prixtel Rate Limits
  slug: prixtel-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 20.4
      score: 7.3
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prixtel/prixtel-2026-09-02T152051.png
security:
- kind: domain-security
  name: Prixtel Domain Security
  slug: prixtel-domain-security
  summary_line: TLSv1.2 · DMARC
slug: prixtel
tags:
- Company
- Consumer
- Telecommunications
- Mobile
- MVNO
- Mobile Network Operator
- Mobile Plans
- Wireless
- France
- Europe
website: https://www.prixtel.com/
---
