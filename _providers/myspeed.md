---
access_model:
  confidence: low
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/myspeed/hosts/myspeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myspeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/myspeed/vendors/myspeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myspeed-vendors.yml
- group: auth
  href: https://artifacts.apis.io/myspeed/security/myspeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myspeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myspeed.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.myspeed.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://myspeed.dev/install
- group: operate
  title: ''
  type: Support
  url: https://myspeed.dev/support
- group: company
  title: ''
  type: Blog
  url: https://myspeed.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gnmyt
- group: operate
  title: ''
  type: Roadmap
  url: https://myspeed.dev/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://myspeed.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myspeed.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myspeed.dev/privacy
- group: other
  href: https://artifacts.apis.io/myspeed/privacy/myspeed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myspeed-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable specification was found on any discovered host.
  evidence:
  - status: 200
    url: https://myspeed.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: MySpeed is an open-source, self-hosted application that automatically runs internet speed tests to monitor download, upload, and ping metrics over time. It provides detailed analytics, visualizations, multilingual support, and integrations with services like Discord, Telegram, and webhooks. Users can schedule tests at flexible intervals, view historical data, and keep their connection data private on their own servers.
image: https://myspeed.dev/assets/img/logo.png
layout: provider
modified: '2026-10-28'
name: MySpeed
nav: Providers
network: true
overview: 'MySpeed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet, Monitoring, Open Source, and Analytics.


  MySpeed''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myspeed/myspeed-2026-11-03T135941.png
security:
- kind: authentication
  name: MySpeed Authentication
  slug: myspeed-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: MySpeed Domain Security
  slug: myspeed-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myspeed
tags:
- Company
- Internet
- Monitoring
- Open Source
- Analytics
website: https://myspeed.dev/
---
