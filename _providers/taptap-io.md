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
api_count: 1
apis:
- description: TapTap Payments API provides endpoints for payment processing, refunds, and transaction queries for the TapTap platform.
  name: TapTap Payments API
  slug: taptap-payments-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/taptap-io/llms/taptap-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taptap-io-llms.txt
- group: other
  href: https://artifacts.apis.io/taptap-io/hosts/taptap-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taptap-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/taptap-io/vendors/taptap-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taptap-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/taptap-io/packages/taptap-io-packages.yml
  title: ''
  type: SDKs
  url: packages/taptap-io-packages.yml
- group: build
  href: https://artifacts.apis.io/taptap-io/packages/taptap-io-packages.yml
  title: ''
  type: Packages
  url: packages/taptap-io-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.taptap.io/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.taptap.io/docs/sdk
- group: docs
  title: ''
  type: Documentation
  url: https://developer.taptap.io/
- group: auth
  href: https://artifacts.apis.io/taptap-io/security/taptap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taptap-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taptap.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.taptap.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taptap.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taptap.io/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://developer.taptap.io/api/mcp
  - status: 200
    url: https://www.taptap.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: TapTap is a mobile gaming platform that curates and distributes a wide variety of games for Android users. It offers top charts, editor’s choices, genre browsing, and personalized recommendations. Users can download games, join a community, and access social features such as forums and live streams. The service emphasizes discoverability, localized content, and partnerships with developers to showcase new releases and exclusive titles.
image: https://assets.tapimg.com/web-app-global/public-static/img/icons/apple-touch-icon-180x180-v3.png
layout: provider
modified: '2026-12-14'
name: Taptap Io
nav: Providers
network: true
overview: 'Taptap Io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Mobile, Platform, Community, and Distribution.


  Taptap Io''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taptap Io Domain Security
  slug: taptap-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: taptap-io
tags:
- Gaming
- Mobile
- Platform
- Community
- Distribution
website: https://www.taptap.io
---
