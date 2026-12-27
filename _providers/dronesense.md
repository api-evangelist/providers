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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for DroneSense platform providing drone program management and data integration.
  name: DroneSense Platform API
  slug: dronesense-platform-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dronesense/well-known/dronesense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dronesense-well-known.yml
- group: other
  href: https://artifacts.apis.io/dronesense/hosts/dronesense-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dronesense-hosts.yml
- group: other
  href: https://artifacts.apis.io/dronesense/vendors/dronesense-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dronesense-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dronesense.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/dronesense/security/dronesense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dronesense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dronesense.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dronesense.com/platform
- group: docs
  title: ''
  type: APIReference
  url: https://www.dronesense.com/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dronesense.com/get-started-with-dronesense?hsLang=en
- group: operate
  title: ''
  type: Support
  url: https://support.dronesense.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.dronesense.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dronesense.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dronesense.com/terms-and-conditions
coverage:
  checked: '2026-11-30'
  detail: OpenAPI spec endpoints on api.dronesense.com return 401, and no machine‑readable spec is published.
  evidence:
  - status: 401
    url: https://api.dronesense.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DroneSense provides a cloud‑based platform that enables public safety agencies, fire & rescue, and emergency management teams to operate drone programs at scale. The solution offers remote drone control, real‑time video streaming, and data integration to command centers, helping first responders improve situational awareness, reduce risk, and protect communities. DroneSense is a property of Versaterm and serves law enforcement, fire services, and emergency management with tailored tactical operations and training resources.
layout: provider
modified: '2026-11-30'
name: DroneSense
nav: Providers
network: true
overview: 'DroneSense is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drone, Public Safety, Emergency Management, and Remote Operations.


  DroneSense''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 18.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DroneSense Domain Security
  slug: dronesense-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dronesense
tags:
- Company
- Drone
- Public Safety
- Emergency Management
- Remote Operations
website: https://www.dronesense.com/
---
