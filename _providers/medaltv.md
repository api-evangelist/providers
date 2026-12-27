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
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 5.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/medaltv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/medaltv/changelog/medaltv-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/medaltv-changelog.yml
- group: auth
  href: https://artifacts.apis.io/medaltv/authentication/medaltv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medaltv-authentication.yml
- group: design
  href: https://artifacts.apis.io/medaltv/conformance/medaltv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medaltv-conformance.yml
- group: other
  href: https://artifacts.apis.io/medaltv/a2a/medaltv-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/medaltv-a2a.yml
- group: other
  href: https://artifacts.apis.io/medaltv/hosts/medaltv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medaltv-hosts.yml
- group: other
  href: https://artifacts.apis.io/medaltv/vendors/medaltv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medaltv-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://medal.tv/security
- group: start
  title: ''
  type: Login
  url: https://medal.tv/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://medal.tv/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.medal.tv/
- group: start
  title: ''
  type: GettingStarted
  url: https://medal.tv/portal/docs/auto-clipping
- group: auth
  href: https://artifacts.apis.io/medaltv/security/medaltv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medaltv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/medaltv/security/medaltv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medaltv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medal.tv
- group: docs
  title: ''
  type: Documentation
  url: https://docs.medal.tv
- group: operate
  title: ''
  type: Support
  url: https://support.medal.tv
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medal.tv
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medal.tv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medal.tv/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://support.medal.tv/mcp
  - status: 200
    url: https://medal.tv
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Medal.tv provides a free, cross‑platform clipping tool that lets gamers record, edit, and share gameplay highlights instantly. The service works on PC and mobile, offering automatic clipping, a built‑in editor, and integration with popular platforms. Medal aims to make game capture simple for everyone, not just streamers, and includes features like cloud storage, premium upgrades, and community sharing.
image: https://cdn.medal.tv/assets/next/hp2/og/home.f82f6a89.webp
layout: provider
modified: '2026-12-15'
name: Medal.tv
nav: Providers
network: true
overview: 'Medal.tv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video, Clip, and Free.


  Medal.tv''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, support, and 14 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 26.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 48.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Medal.tv Authentication
  slug: medaltv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Medal.tv Domain Security
  slug: medaltv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Medal.tv Vulnerability Disclosure
  slug: medaltv-vulnerability-disclosure
  summary_line: no policy recorded
slug: medaltv
tags:
- Company
- Gaming
- Video
- Clip
- Free
- Cross-Platform
website: https://medal.tv
---
