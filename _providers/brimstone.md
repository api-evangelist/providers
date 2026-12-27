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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/brimstone/security/brimstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brimstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brimstone.com/
- group: company
  title: ''
  type: Blog
  url: https://www.brimstone.com/media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brimstone.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/brimstone/privacy/brimstone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brimstone-privacy-policy.yml
created: '2026-07-17'
description: Brimstone is a materials technology company decarbonizing heavy industry through a single-rock co-production process it calls the Rock Refinery. From ordinary calcium silicate rock it extracts multiple high-value materials at once - carbon-negative Portland cement and supplementary cementitious materials, alumina and aluminum, magnesium, titanium, iron/steel feedstock and critical minerals - aiming to use 100% of the feed rock and eliminate tailings while cutting process emissions. The company uses commercially available equipment for a low-cost, market-ready approach, and has secured commitments including Amazon as a buyer of low-carbon cement from its first commercial plant. Brimstone is a private heavy-industry / climate-tech company backed by DCVC and Fifth Wall; it operates no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brimstone.png
layout: provider
modified: '2026-07-18'
name: Brimstone
nav: Providers
network: true
overview: 'Brimstone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Materials, Cement, and Decarbonization.


  Brimstone''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.35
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brimstone/brimstone-2026-07-25T203905.png
security:
- kind: domain-security
  name: Brimstone Domain Security
  slug: brimstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brimstone
tags:
- Company
- Climate Tech
- Materials
- Cement
- Decarbonization
- Critical Minerals
- Manufacturing
- Heavy Industry
website: https://www.brimstone.com/
---
