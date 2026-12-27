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
  url: https://wikidocs.io
- group: auth
  href: https://artifacts.apis.io/wikidocs/security/wikidocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikidocs-domain-security.yml
created: '2026-07-17'
description: 'Wikidocs was a real-time collaboration startup (wikidocs.io) that built a framework for turning any web page into a live, editable, multi-user "docs" service — enabling real-time content creation, editing, and sharing directly in the browser without waiting for updated versions. Backed by Speedinvest, the company was acquired by Atlassian in September 2014 and its collaboration technology was folded into Atlassian''s products. Wikidocs no longer operates as an independent product: its former domain, wikidocs.io, is now a parked and email-forwarded registrar domain with no live developer portal, API, documentation, or machine-readable surface to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wikidocs.png
layout: provider
modified: '2026-07-21'
name: Wikidocs
nav: Providers
network: true
overview: Wikidocs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Real-Time, Documentation, and Productivity.
random_paper: 21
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
    artifact_dirs: 2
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
security:
- kind: domain-security
  name: Wikidocs Domain Security
  slug: wikidocs-domain-security
  summary_line: no transport/DNS hardening detected
slug: wikidocs
tags:
- Company
- Collaboration
- Real-Time
- Documentation
- Productivity
- Acquired
- Software-as-a-Service
website: https://wikidocs.io
---
