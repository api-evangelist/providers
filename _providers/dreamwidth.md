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
  href: https://artifacts.apis.io/dreamwidth/hosts/dreamwidth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreamwidth-hosts.yml
- group: other
  href: https://artifacts.apis.io/dreamwidth/vendors/dreamwidth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreamwidth-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dreamwidth.org/
- group: start
  title: ''
  type: Login
  url: https://www.dreamwidth.org/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/sass/dart-sass/releases
- group: docs
  title: ''
  type: Documentation
  url: https://doc.dreamwidth.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dreamwidth
- group: auth
  href: https://artifacts.apis.io/dreamwidth/security/dreamwidth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamwidth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dreamwidth.org/
- group: docs
  title: ''
  type: APIReference
  url: https://www.dreamwidth.org/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dreamwidth.org/create
- group: operate
  title: ''
  type: Support
  url: https://www.dreamwidth.org/support/
- group: company
  title: ''
  type: Blog
  url: https://dw-news.dreamwidth.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dreamwidth.org/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreamwidth.org/legal/privacy
- group: other
  href: https://artifacts.apis.io/dreamwidth/privacy/dreamwidth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dreamwidth-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation pages return HTML without machine‑readable OpenAPI or other contracts.
  evidence:
  - status: 200
    url: https://www.dreamwidth.org/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Dreamwidth Studios is an independent, open‑source, community‑centric service that provides a platform for creative artists to share writing, artwork, and thoughts. It offers fine‑grained privacy controls, diverse communities, and supports a wide range of topics. The service is free to join, with optional paid features, and emphasizes diversity, open‑source development, and user‑driven content.
layout: provider
modified: '2026-10-28'
name: Dreamwidth
nav: Providers
network: true
overview: 'Dreamwidth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Community, Creative, and Platform.


  Dreamwidth''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/dreamwidth/dreamwidth-2026-11-03T131035.png
security:
- kind: domain-security
  name: Dreamwidth Domain Security
  slug: dreamwidth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dreamwidth
tags:
- Company
- Open Source
- Community
- Creative
- Platform
website: https://www.dreamwidth.org/
---
