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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/coursedog/well-known/coursedog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coursedog-well-known.yml
- group: other
  href: https://artifacts.apis.io/coursedog/hosts/coursedog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coursedog-hosts.yml
- group: other
  href: https://artifacts.apis.io/coursedog/vendors/coursedog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coursedog-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coursedog.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coursedog.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.coursedog.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coursedog
- group: auth
  href: https://artifacts.apis.io/coursedog/security/coursedog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coursedog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coursedog.com
- group: other
  href: https://artifacts.apis.io/coursedog/privacy/coursedog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coursedog-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.coursedog.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Coursedog provides an integrated academic operations platform that empowers higher education administrators with scheduling, curriculum management, online catalogs, and comprehensive academic reporting tools. The solution aims to streamline campus workflows, improve data visibility, and enhance the student experience, positioning Coursedog as a trusted partner in the education technology ecosystem.
image: https://cdn.prod.website-files.com/671f67e74337377deb9a3cb5/67aa2e6258db9538fc9e2246_OG%20-Home.png
layout: provider
modified: '2026-10-22'
name: Coursedog
nav: Providers
network: true
overview: 'Coursedog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Software-as-a-Service, Academic Operations, and Scheduling.


  Coursedog''s developer surface includes documentation and 9 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coursedog/coursedog-2026-11-03T125438.png
security:
- kind: domain-security
  name: Coursedog Domain Security
  slug: coursedog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coursedog
tags:
- Company
- Education
- Software-as-a-Service
- Academic Operations
- Scheduling
website: https://www.coursedog.com
---
