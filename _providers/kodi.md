---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kodi offers developer resources and documentation but does not publish a public API contract.
  name: Kodi Developer Resources
  slug: kodi-developer-resources
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/kodi/hosts/kodi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodi-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodi/vendors/kodi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodi-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://kodi.tv/about/team
- group: auth
  href: https://artifacts.apis.io/kodi/security/kodi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kodi/security/kodi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kodi.tv/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev-kit.kodi.tv/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kodi.tv/
- group: company
  title: ''
  type: Blog
  url: https://kodi.tv/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xbmc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kodi.tv/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kodi.tv/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kodi.tv/about/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://kodi.tv/download
- group: commercial
  href: https://artifacts.apis.io/kodi/terms/kodi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kodi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kodi/privacy/kodi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kodi/eligibility/kodi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kodi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kodi/data-license/kodi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kodi-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Kodi provides developer documentation but does not publish any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://kodi.tv/contribute/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Kodi is an open-source home theater software project that provides a media center platform for playing videos, music, pictures, and games on a wide range of devices and operating systems. It supports a large catalog of community add-ons, offers a customizable 10-foot user interface for TVs, and enables streaming, live TV, and media library management. The project is maintained by the non-profit Kodi Foundation and a global volunteer community, emphasizing openness, extensibility, and cross‑platform compatibility.
image: https://avatars.githubusercontent.com/u/199122?v=4
layout: provider
modified: '2026-10-28'
name: Kodi
nav: Providers
network: true
overview: 'Kodi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Home-Theater, Open Source, Entertainment, and Software.


  Kodi''s developer surface includes documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: Kodi Plans Pricing
  plan_count: 0
  slug: kodi-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Kodi Rate Limits
  slug: kodi-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 20.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodi/kodi-2026-11-03T134456.png
security:
- kind: authentication
  name: Kodi Authentication
  slug: kodi-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Kodi Domain Security
  slug: kodi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kodi
tags:
- Media
- Home-Theater
- Open Source
- Entertainment
- Software
website: https://kodi.tv/
---
