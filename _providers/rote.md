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
  type: Blog
  url: https://tryrote.com/blog/
- group: auth
  href: https://artifacts.apis.io/rote/security/rote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryrote.com/
created: '2026-07-17'
description: Rote is an AI-native insurance department for auto body shops, backed by Y Combinator (Winter 2027 batch). The platform uses AI agents to handle the entire negotiation lifecycle between collision-repair shops and insurance carriers, autonomously filing and defending claims using technical repair data so that shops recover revenue lost to denied or undervalued estimates. Founded in San Francisco by Aditya Mittal and Gabriel Castillo, Rote is an early-stage company presenting a marketing website only; no public API, developer portal, SDK, or OpenAPI surface has been published to date. This profile was surfaced as a Y Combinator portfolio lead and enriched from the company's public website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rote.png
layout: provider
modified: '2026-10-06'
name: Rote
nav: Providers
network: true
overview: 'Rote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Artificial Intelligence, and AI Agents.


  Rote''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 16.6
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.93
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rote/rote-2026-09-02T154133.png
security:
- kind: domain-security
  name: Rote Domain Security
  slug: rote-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rote
tags:
- Company
- Insurance
- Insurtech
- Artificial Intelligence
- AI Agents
- Claims
- Automotive
- Auto Body
- Collision Repair
website: https://tryrote.com/
---
