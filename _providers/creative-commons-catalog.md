---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://api.creativecommons.engineering/'', ''status'': 301, ''note'': ''declared website redirects to https://api.openverse.org/v1/ — a different registrable domain (creativecommons.engineering -> openverse.org), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Search among openly licensed and public domain works
  name: Creative Commons Catalog
  slug: creative-commons-catalog
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/creative-commons-catalog/security/creative-commons-catalog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creative-commons-catalog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.creativecommons.engineering/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Search among openly licensed and public domain works
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/creative-commons-catalog.png
layout: provider
modified: '2026-05-28'
name: Creative Commons Catalog
nav: Providers
network: true
overview: Creative Commons Catalog is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source Projects and Public APIs.
random_paper: 0
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.67
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/creative-commons-catalog/creative-commons-catalog-2026-06-20T175218.png
security:
- kind: domain-security
  name: Creative Commons Catalog Domain Security
  slug: creative-commons-catalog-domain-security
  summary_line: TLSv1.2
slug: creative-commons-catalog
tags:
- Open Source Projects
- Public APIs
website: https://api.creativecommons.engineering/
---
