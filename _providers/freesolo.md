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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: API for Freesolo platform backend providing authentication, billing, and training services.
  name: Freesolo Platform API
  slug: freesolo-platform-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/freesolo/security/freesolo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freesolo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freesolo.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freesolo.co
- group: company
  title: ''
  type: Blog
  url: https://freesolo.co/blog
- group: operate
  title: ''
  type: Support
  url: https://freesolo.co/contact
created: '2026-12-16'
description: Freesolo is a full‑stack platform that provides tools for autonomous, efficient, and inexpensive training of small machine‑learning models. It offers a suite of services enabling developers to train, fine‑tune, and deploy models with minimal infrastructure overhead, targeting startups and research teams seeking rapid iteration and cost‑effective solutions.
layout: provider
modified: '2026-12-16'
name: Freesolo
nav: Providers
network: true
overview: 'Freesolo is listed with 1 API on the [APIs.io](https://apis.io/) network: Platform API. Tagged areas include Company, Machine Learning, Platform, Training, and Artificial Intelligence.


  Freesolo''s developer surface includes documentation, engineering blog, support, and 2 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 3
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 43.3
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: true
    score: 22.2
security:
- kind: domain-security
  name: Freesolo Domain Security
  slug: freesolo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: freesolo
tags:
- Company
- Machine Learning
- Platform
- Training
- Artificial Intelligence
website: https://freesolo.co
---
