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
api_count: 1
apis:
- description: Epraise provides a school rewards system API documented on their help site.
  name: Epraise API
  slug: epraise-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/epraise/hosts/epraise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epraise-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.epraise.co.uk/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.epraise.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://epraise.co.uk/blog
- group: auth
  href: https://artifacts.apis.io/epraise/security/epraise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/epraise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/epraise/security/epraise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epraise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epraise.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://epraise.co.uk/features
coverage:
  checked: '2026-11-16'
  detail: Help site provides no OpenAPI or other machine-readable API spec.
  evidence:
  - status: 404
    url: https://help.epraise.co.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: ePraise provides a comprehensive school rewards system, seating plans, homework management, and parent‑teacher communication tools. Their platform helps schools motivate students with points, badges, and certificates, while offering wellbeing, behaviour management, extra‑curricular activities, and robust reporting features. ePraise aims to improve school administration efficiency and student engagement through an integrated, cloud‑based solution.
layout: provider
modified: '2026-11-15'
name: Epraise
nav: Providers
network: true
overview: 'Epraise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, School Tech, Rewards, Engagement, and Platform.


  Epraise''s developer surface includes support, engineering blog, documentation, and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epraise Domain Security
  slug: epraise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Epraise Trust Center
  slug: epraise-trust-center
  summary_line: trust center published
slug: epraise
tags:
- Education
- School Tech
- Rewards
- Engagement
- Platform
website: https://epraise.co.uk/
---
