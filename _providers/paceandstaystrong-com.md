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
  href: https://artifacts.apis.io/paceandstaystrong-com/well-known/paceandstaystrong-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paceandstaystrong-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/paceandstaystrong-com/hosts/paceandstaystrong-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paceandstaystrong-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/paceandstaystrong-com/vendors/paceandstaystrong-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paceandstaystrong-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paceandstaystrong-com/security/paceandstaystrong-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paceandstaystrong-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paceandstaystrong.com/
- group: docs
  title: ''
  type: Documentation
  url: https://paceandstaystrong.com/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.paceandstaystrong.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://paceandstaystrong.com/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paceandstaystrong.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paceandstaystrong.com/terms.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.paceandstaystrong.com/mcp
  - status: 200
    url: https://paceandstaystrong.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Long Run Hybrid Coach is an AI‑powered personal trainer that creates combined running and strength‑training plans. It reads completed activities from your Intervals.icu account, adjusts plans when you miss sessions, and lets you export or delete your data. Operated by an independent developer in Taiwan, the service offers a plugin for Claude and ChatGPT, and a web interface for getting started.
image: https://paceandstaystrong.com/assets/long-run-hybrid-coach-logo.png
layout: provider
modified: '2026-11-20'
name: Long Run Hybrid Coach
nav: Providers
network: true
overview: 'Long Run Hybrid Coach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Fitness, Coaching, Running, and Strength Training.


  Long Run Hybrid Coach''s developer surface includes documentation, API reference, support, and 7 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Long Run Hybrid Coach Domain Security
  slug: paceandstaystrong-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paceandstaystrong-com
tags:
- Artificial Intelligence
- Fitness
- Coaching
- Running
- Strength Training
website: https://paceandstaystrong.com/
---
