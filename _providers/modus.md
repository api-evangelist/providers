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
  href: https://artifacts.apis.io/modus/security/modus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modus-domain-security.yml
- group: other
  title: Compass
  type: ParentCompany
  url: https://apis.io/providers/compass-real-estate/
- group: company
  title: ''
  type: Website
  url: https://modusclosing.com
created: '2026-07-17'
description: Modus (Modus Technologies, formerly Modus Closing) was a real estate closing, title, and escrow technology startup backed by 500 Global and Lightspeed Venture Partners. It built software to modernize the home-closing experience for buyers, sellers, and real estate agents. Modus was acquired by Compass in 2021; its standalone product was wound down and folded into Compass. As of this enrichment pass, modusclosing.com serves only a Compass-branded placeholder page (titled "Modus Technologies") that loads Compass CDN assets, and the company publishes no developer portal, documentation, OpenAPI/AsyncAPI specs, SDKs, or any other public API surface. This profile is retained as an honest historical company record with no API artifacts to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modus.png
layout: provider
modified: '2026-07-20'
name: Modus
nav: Providers
network: true
overview: Modus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Title and Escrow, and Home Closing.
random_paper: 32
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 4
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
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modus/modus-2026-08-07T184036.png
security:
- kind: domain-security
  name: Modus Domain Security
  slug: modus-domain-security
  summary_line: TLSv1.3
slug: modus
tags:
- Company
- Real Estate
- PropTech
- Title and Escrow
- Home Closing
- Acquired
website: https://modusclosing.com
---
