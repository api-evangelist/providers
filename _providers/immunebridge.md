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
  href: https://artifacts.apis.io/immunebridge/security/immunebridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immunebridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.immunebridge.com/
- group: company
  title: ''
  type: Blog
  url: https://www.immunebridge.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immunebridge.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/immunebridge/privacy/immunebridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immunebridge-privacy-policy.yml
created: '2026-07-17'
description: ImmuneBridge is a San Francisco biotech company building a first-in-class integrated screening and manufacturing platform for allogeneic cell therapies. The company screens and expands stem cells from multiple sources (umbilical cord blood, mobilized blood, bone marrow), uses high-throughput automated assays with machine-learning models to predict donor and process performance early, and scales production with IBR403, a small molecule enabling up to 100,000-fold expansion of hematopoietic stem cells. The stated goal is to manufacture tens of thousands of affordable, high-quality immune cell doses (HSCs, NK cells, T cells, and more) from a single cord blood unit. ImmuneBridge is backed by Insight Partners, NFX Bio, M Ventures, and other institutional investors. This profile was enriched by the API Evangelist pipeline; the company publishes no public API or developer surface.
image: https://cdn.prod.website-files.com/68d83bf74448ab977940e693/68db372f2c222ae10049d240_IB%2BHorizontal%2BLogo%2BBlack.webp
layout: provider
modified: '2026-07-19'
name: ImmuneBridge
nav: Providers
network: true
overview: 'ImmuneBridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Therapeutics, and Immunology.


  ImmuneBridge''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immunebridge/immunebridge-2026-07-25T222132.png
security:
- kind: domain-security
  name: ImmuneBridge Domain Security
  slug: immunebridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: immunebridge
tags:
- Company
- Biotechnology
- Cell Therapy
- Therapeutics
- Immunology
- Bioprocessing
- Life Sciences
website: https://www.immunebridge.com/
---
