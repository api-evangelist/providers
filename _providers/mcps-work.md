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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mcps-work/well-known/mcps-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcps-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcps-work/hosts/mcps-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcps-work-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://mcps.work/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcps.work/privacy/
- group: auth
  href: https://artifacts.apis.io/mcps-work/security/mcps-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcps-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcps.work/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcps.work/mcp
  - status: 200
    url: https://mcps.work/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Henkei Corporation, operating under the mcps.work brand, provides digital trust consulting, frameworks, AI automation, and governance solutions. Their mission is to unite people, technology, and governance so organisations can move forward with confidence, offering frameworks, training, and personalized consultation to champion digital trust.
layout: provider
modified: '2026-11-18'
name: Henkei Corporation
nav: Providers
network: true
overview: 'Henkei Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Trust, Consulting, Artificial Intelligence, and Governance.


  Henkei Corporation''s developer surface includes support and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 7.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcps-work/mcps-work-2026-12-08T230456.png
security:
- kind: domain-security
  name: Henkei Corporation Domain Security
  slug: mcps-work-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mcps-work
tags:
- Company
- Digital Trust
- Consulting
- Artificial Intelligence
- Governance
website: https://mcps.work/
---
