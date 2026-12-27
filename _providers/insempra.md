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
  href: https://artifacts.apis.io/insempra/security/insempra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insempra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insempra.bio/
- group: company
  title: ''
  type: Blog
  url: https://insempra.bio/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insempra.bio/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://insempra.bio/contact/
- group: other
  href: https://artifacts.apis.io/insempra/privacy/insempra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insempra-privacy-policy.yml
created: '2026-07-17'
description: Insempra is a biotechnology company that produces sustainable, bio-based ingredients using precision fermentation. It develops alternatives to petrochemical and naturally-extracted ingredients for the beauty and personal care, food and nutrition, and fibers and performance materials industries. Products include a bio-based Phenyl Ethyl Alcohol fragrance ingredient, an Omega-7 biolipid, and Biomelanin (in development), produced from agricultural and forestry waste streams through circular manufacturing. Insempra is a portfolio company of EQT Ventures and is tracked in the API Evangelist network as a company profile; it publishes no public API or developer surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insempra.png
layout: provider
modified: '2026-07-19'
name: Insempra
nav: Providers
network: true
overview: 'Insempra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Precision Fermentation, Synthetic Biology, and Sustainability.


  Insempra''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.2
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
screenshot: https://apis.io/screenshots/insempra/insempra-2026-07-25T222523.png
security:
- kind: domain-security
  name: Insempra Domain Security
  slug: insempra-domain-security
  summary_line: TLSv1.3
slug: insempra
tags:
- Company
- Biotechnology
- Precision Fermentation
- Synthetic Biology
- Sustainability
- Bio-based Materials
- Ingredients
website: https://insempra.bio/
---
