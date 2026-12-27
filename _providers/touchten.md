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
- group: company
  title: ''
  type: Website
  url: https://www.touchten.com/
- group: auth
  href: https://artifacts.apis.io/touchten/security/touchten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touchten-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/touchten/llms/touchten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/touchten-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.touchten.com/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.touchten.com/contact-us.html
- group: other
  href: https://artifacts.apis.io/touchten/privacy/touchten-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/touchten-privacy-policy.yml
created: '2026-07-17'
description: Touchten (Touchten Pte. Ltd.) is an award-winning mobile game studio headquartered in Jakarta, Indonesia, and an early 500 Global (500 Startups) portfolio company. Its casual games - including Piper's Pet Cafe, Royal Garden Tales, Dessert Chain, Warung Chain Go Food Express, and the Teka-Teki Saku (TTS) crossword series - are published on the App Store and Google Play, are played by millions worldwide, and cater especially to the underserved women gamers market in the US and Europe. Touchten won the Google Play Indonesia Games Contest and received the Forbes Indonesia Rising Global Stars Award. The company publishes no developer portal or public API surface.
image: https://www.touchten.com/dist/favicon/android-icon-192x192.png
layout: provider
modified: '2026-07-21'
name: Touchten
nav: Providers
network: true
overview: 'Touchten is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Games, Casual Games, and Entertainment.


  Touchten''s developer surface includes support and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/touchten/touchten-2026-09-02T163950.png
security:
- kind: domain-security
  name: Touchten Domain Security
  slug: touchten-domain-security
  summary_line: TLSv1.3
slug: touchten
tags:
- Company
- Gaming
- Mobile Games
- Casual Games
- Entertainment
- Indonesia
website: https://www.touchten.com/
---
