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
  href: https://artifacts.apis.io/protent/security/protent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protent-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.protent.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://www.protent.ai/
- group: other
  title: ''
  type: Company
  url: https://www.ycombinator.com/companies/protent
created: '2026-07-17'
description: Protent is a San Francisco based Y Combinator (Winter 2026) startup building a real-time video intelligence platform for law enforcement and public safety teams. Its software monitors many live surveillance, CCTV, and bodycam feeds at once, automatically prioritizing critical streams when escalation or volatility is detected, and lets teams run natural-language searches across active feeds (for example, "a person in a red hoodie with a backpack"). Founded in 2025 by Srihan Balaji (ex-Lockheed Martin Research, AWS) and Abhisheik Sharma (CTO, NLP/sentiment analysis), the company works with police departments in the Atlanta, Chicago, and St. Louis metro areas. As of this profile, Protent publishes a marketing website only and exposes no public API, developer documentation, or SDK surface.
image: https://raw.githubusercontent.com/api-evangelist/protent/refs/heads/main/apis.yml
layout: provider
modified: '2026-10-06'
name: Protent
nav: Providers
network: true
overview: 'Protent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Law Enforcement, Video Intelligence, and Artificial Intelligence.


  Protent''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 4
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/protent/protent-2026-09-02T152225.png
security:
- kind: domain-security
  name: Protent Domain Security
  slug: protent-domain-security
  summary_line: TLSv1.3 · DMARC
slug: protent
tags:
- Company
- Public Safety
- Law Enforcement
- Video Intelligence
- Artificial Intelligence
- Computer Vision
- Security
- Surveillance
website: https://www.protent.ai/
---
