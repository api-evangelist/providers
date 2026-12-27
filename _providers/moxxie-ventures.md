---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/moxxie-ventures/security/moxxie-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moxxie-ventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moxxie.vc/
- group: other
  title: ''
  type: X
  url: https://twitter.com/moxxieventures
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moxxie-ventures
- group: company
  title: ''
  type: Careers
  url: https://careers.moxxie.vc/
created: '2026-07-17'
description: Moxxie Ventures is an early-stage (pre-seed and seed) venture capital firm founded in 2019 by Katie Jacobs Stanton, backing exceptional, technical founders building a better future. The firm writes $500K-$2M checks (typically ~$1.5M for roughly 10% ownership) across enterprise software, climate, consumer, fintech, healthcare, infrastructure (dev platforms, robotics, autonomy) and vertical AI, and has raised three funds including a $95M third fund in 2024. Its 100+ portfolio companies include Airtable, Calm, Carta, Coinbase, Lime, Opendoor and Tipalti. Moxxie publishes no public API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moxxie-ventures.png
layout: provider
modified: '2026-07-20'
name: Moxxie Ventures
nav: Providers
network: true
overview: Moxxie Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Investment, Seed Stage, and Early Stage.
random_paper: 3
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moxxie-ventures/moxxie-ventures-2026-08-07T184407.png
security:
- kind: domain-security
  name: Moxxie Ventures Domain Security
  slug: moxxie-ventures-domain-security
  summary_line: TLSv1.3 · HSTS
slug: moxxie-ventures
tags:
- Company
- Venture Capital
- Investment
- Seed Stage
- Early Stage
- Fund
- Vertical AI
website: https://www.moxxie.vc/
---
