---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/vibsync-com/authentication/vibsync-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibsync-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vibsync-com/well-known/vibsync-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibsync-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibsync-com/hosts/vibsync-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibsync-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibsync-com/vendors/vibsync-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibsync-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vibsync-com/security/vibsync-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibsync-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibsync.com/
- group: company
  title: ''
  type: Blog
  url: https://vibsync.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://vibsync.com/getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibsync.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibsync.com/terms
- group: start
  title: ''
  type: Login
  url: https://console.vibsync.com/
created: '2026-11-28'
description: VibSync provides a collaborative platform that synchronizes data across devices and services, enabling teams to share files, notes, and workflows in real time. The service offers secure storage, granular access controls, and integration with popular productivity tools, aiming to streamline remote collaboration for businesses and developers. VibSync emphasizes privacy, data residency options, and compliance with standards such as SOC 2 and ISO.
image: https://vibsync.com/og.png?v=ai-team-memory
layout: provider
modified: '2026-11-28'
name: VibSync
nav: Providers
network: true
overview: 'VibSync is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Cloud Storage, Real-time Sync, and Security.


  VibSync''s developer surface includes authentication, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VibSync Authentication
  slug: vibsync-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VibSync Domain Security
  slug: vibsync-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vibsync-com
tags:
- Collaboration
- Cloud Storage
- Real-time Sync
- Security
website: https://vibsync.com/
---
