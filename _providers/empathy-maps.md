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
  href: https://artifacts.apis.io/empathy-maps/security/empathy-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empathy-maps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nngroup.com/articles/empathy-mapping/
created: '2025-01-01'
description: An empathy map is a collaborative visualization tool used to articulate what is known about a particular type of user. It externalizes knowledge about users in order to create a shared understanding of user needs, and aids in decision making. Empathy maps are used in design thinking and UX design to build empathy with target users.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/empathy-maps.png
layout: provider
modified: '2026-04-28'
name: Empathy Maps
nav: Providers
network: true
overview: Empathy Maps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Design Thinking, User Research, and UX Design.
random_paper: 38
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.33
  coverage:
    artifact_dirs: 4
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
  previous_composite: 2.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/empathy-maps/empathy-maps-2026-06-20T180639.png
security:
- kind: domain-security
  name: Empathy Maps Domain Security
  slug: empathy-maps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: empathy-maps
tags:
- Collaboration
- Design Thinking
- User Research
- UX Design
website: https://www.nngroup.com/articles/empathy-mapping/
---
