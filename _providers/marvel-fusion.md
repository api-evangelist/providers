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
  url: https://marvelfusion.com/
- group: company
  title: ''
  type: Blog
  url: https://marvelfusion.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://marvelfusion.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marvelfusion.com/data-protection-declaration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marvelfusion.com/terms-and-conditions-of-purchase
- group: auth
  href: https://artifacts.apis.io/marvel-fusion/security/marvel-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marvel-fusion-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/marvel-fusion/terms/marvel-fusion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marvel-fusion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marvel-fusion/privacy/marvel-fusion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marvel-fusion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marvel-fusion/eligibility/marvel-fusion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marvel-fusion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/marvel-fusion/ai-preferences/marvel-fusion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/marvel-fusion-ai-preferences.yml
created: '2026-07-17'
description: Marvel Fusion is a Munich-based deep-tech company founded in 2019 that is developing laser-based inertial confinement fusion energy. It combines a proprietary fast-ignition approach with innovations across lasers, fuel targets, and power-plant design to make commercial fusion power viable, building on the National Ignition Facility 2022 ignition breakthrough. The company operates in Germany and the United States, with a demonstration facility in Fort Collins, Colorado, and has raised over $400M from venture capital, industrial partners, and public funding. As a physics and energy-infrastructure company it publishes no public developer API, SDK, or MCP surface; this profile captures its corporate identity and web/domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marvel-fusion.png
layout: provider
modified: '2026-07-20'
name: Marvel Fusion
nav: Providers
network: true
overview: 'Marvel Fusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Fusion Energy, Clean Energy, and Lasers.


  Marvel Fusion''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marvel-fusion/marvel-fusion-2026-10-11T191354.png
security:
- kind: domain-security
  name: Marvel Fusion Domain Security
  slug: marvel-fusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marvel-fusion
tags:
- Company
- Deep Tech
- Fusion Energy
- Clean Energy
- Lasers
- Energy
- Climate Tech
website: https://marvelfusion.com/
---
