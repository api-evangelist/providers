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
api_count: 1
apis:
- description: Scuba provides a shared‑context engine API for capturing and retrieving team knowledge. Details are described on the product pages.
  name: Scuba API
  slug: scuba-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/scuba-app/changelog/scuba-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scuba-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/scuba-app/conformance/scuba-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scuba-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scuba-app/well-known/scuba-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scuba-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/scuba-app/hosts/scuba-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scuba-app-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://scuba.app/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://scuba.app/whats-new
- group: auth
  href: https://artifacts.apis.io/scuba-app/security/scuba-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scuba-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scuba-app/security/scuba-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scuba-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scuba.app/
- group: operate
  title: ''
  type: Support
  url: https://scuba.app/support
- group: company
  title: ''
  type: Blog
  url: https://scuba.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scuba.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scuba.app/terms
coverage:
  checked: '2026-11-24'
  detail: Main site returns a JavaScript shell with no machine‑readable API spec discovered despite probing common spec URLs.
  evidence:
  - status: 200
    url: https://scuba.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Scuba is a shared‑context engine that helps teams capture, organize, and retrieve the collective knowledge and ideas that power their work. By automatically surfacing relevant information and integrating AI‑driven insights, Scuba keeps teams aligned, prevents knowledge loss, and accelerates decision‑making across projects and agents.
image: https://assets.scuba.app/ts-web/assets/og-image-BHh5K2QD.jpg
layout: provider
modified: '2026-11-23'
name: Scuba
nav: Providers
network: true
overview: 'Scuba is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Knowledge Management, Team Productivity, and Startups.


  Scuba''s developer surface includes changelog, support, engineering blog, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 17.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scuba Domain Security
  slug: scuba-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Scuba Trust Center
  slug: scuba-app-trust-center
  summary_line: trust center published
slug: scuba-app
tags:
- Artificial Intelligence
- Collaboration
- Knowledge Management
- Team Productivity
- Startups
website: https://scuba.app/
---
