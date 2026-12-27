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
- group: other
  href: https://artifacts.apis.io/joaoapps-join/hosts/joaoapps-join-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joaoapps-join-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joaoapps.com/autoweb/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joaoapps.com/join/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://joaoapps.com/join/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://joaoapps.com/autoremote/eventghost/
- group: auth
  href: https://artifacts.apis.io/joaoapps-join/security/joaoapps-join-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joaoapps-join-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joaoapps.com/
- group: other
  href: https://artifacts.apis.io/joaoapps-join/privacy/joaoapps-join-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joaoapps-join-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Access to API specifications is blocked by a 403 response requiring authentication.
  evidence:
  - status: 403
    url: https://joaoapps.com/graphql
  reason: partner-login
  state: gated
created: '2026-10-28'
description: 'Join and Tasker (joaoapps) is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-28'
name: Join and Tasker (joaoapps)
nav: Providers
network: true
overview: 'Join and Tasker (joaoapps) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Join and Tasker (joaoapps)''s developer surface includes changelog, getting-started guide, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 33.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joaoapps-join/joaoapps-join-2026-11-03T134153.png
security:
- kind: domain-security
  name: Join and Tasker (joaoapps) Domain Security
  slug: joaoapps-join-domain-security
  summary_line: TLSv1.3 · DMARC
slug: joaoapps-join
tags:
- Company
website: https://joaoapps.com/
---
