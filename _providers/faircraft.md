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
  href: https://artifacts.apis.io/faircraft/security/faircraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faircraft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faircraft.bio/
created: '2026-07-17'
description: Faircraft is a biotechnology company creating a new class of cultivated materials, starting with real leather grown in the lab from animal cells rather than raised on farms. Using cell biology and protein engineering, it produces genuine leather (product lines FCL_001 through FCL_006) with the look, feel, and performance of traditional hides but with a lower environmental footprint and no animal farming, and customizable properties for fashion, automotive, and luxury brands. Backed by Kindred Ventures, Faircraft is a materials-science company with no public developer or API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/faircraft.png
layout: provider
modified: '2026-07-19'
name: Faircraft
nav: Providers
network: true
overview: Faircraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cultivated Leather, Advanced Materials, and Sustainability.
random_paper: 26
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/faircraft/faircraft-2026-07-25T214149.png
security:
- kind: domain-security
  name: Faircraft Domain Security
  slug: faircraft-domain-security
  summary_line: TLSv1.3 · DMARC
slug: faircraft
tags:
- Company
- Biotechnology
- Cultivated Leather
- Advanced Materials
- Sustainability
- Manufacturing
website: https://faircraft.bio/
---
