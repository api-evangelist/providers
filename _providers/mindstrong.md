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
  href: https://artifacts.apis.io/mindstrong/security/mindstrong-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindstrong-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindstrong.com
- group: build
  href: https://artifacts.apis.io/mindstrong/packages/mindstrong-packages.yml
  title: ''
  type: Packages
  url: packages/mindstrong-packages.yml
created: '2026-07-17'
description: Mindstrong (Mindstrong Health) was a digital mental health company backed by General Catalyst that combined a virtual behavioral-health care team with a research program in "digital biomarkers" — passively measuring cognition and mood from smartphone interaction patterns. The company wound down its consumer care operations around 2023. It never published a public developer API, documentation portal, or API reference; its primary domains no longer serve a live site. The one first-party software artifact located is a Python research library (digital biomarker model fitting) published to PyPI by the company's data science team. This profile is retained in the API Evangelist network as an enriched company record with no public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindstrong.png
layout: provider
modified: '2026-07-20'
name: Mindstrong
nav: Providers
network: true
overview: Mindstrong is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Digital Health, Behavioral Health, and Digital Biomarkers.
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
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
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mindstrong Domain Security
  slug: mindstrong-domain-security
  summary_line: DNSSEC · DMARC
slug: mindstrong
tags:
- Company
- Mental Health
- Digital Health
- Behavioral Health
- Digital Biomarkers
- Health Tech
website: https://mindstrong.com
---
