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
  href: https://artifacts.apis.io/fifthdoor/security/fifthdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fifthdoor-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://play.fifthdoor.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://play.beta.fifthdoor.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://fifthdoor.com
- group: start
  title: ''
  type: SignUp
  url: https://game.fifthdoor.com/launch
created: '2026-07-17'
description: Fifth Door is a San Francisco-based, Y Combinator-backed (Fall 2025) AI-native gaming startup founded by Amir Ghazvinian and Daniel Kan that lets anyone create, share, and play games simply by describing what they imagine, with no coding required. Its generative-AI platform turns natural-language prompts into playable, customizable games, aiming to collapse the time, cost, and technical complexity of traditional game development for players, creators, and studios. Backed by Felicis, the company runs a consumer web app and does not currently publish a public developer API or documentation.
image: https://cdn.magicpatterns.com/uploads/uE1x64XXGWkWodM5MrdtS7/Screenshot_2026-03-26_at_2.23.09_PM.png
layout: provider
modified: '2026-10-06'
name: Fifth Door
nav: Providers
network: true
overview: 'Fifth Door is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Game Development, Artificial Intelligence, and Generative AI.


  Fifth Door''s developer surface includes engineering blog, signup flow, and 3 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.47
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fifthdoor/fifthdoor-2026-07-25T214436.png
security:
- kind: domain-security
  name: Fifth Door Domain Security
  slug: fifthdoor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fifthdoor
tags:
- Company
- Gaming
- Game Development
- Artificial Intelligence
- Generative AI
- No-Code
- Consumer
- Entertainment
website: https://fifthdoor.com
---
