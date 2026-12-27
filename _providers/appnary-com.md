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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/appnary-com/changelog/appnary-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appnary-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/appnary-com/llms/appnary-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appnary-com-llms.txt
- group: other
  href: https://artifacts.apis.io/appnary-com/hosts/appnary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appnary-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/appnary-com/vendors/appnary-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appnary-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://appnary.com/blog/tiktok-pixel-setup-shopify
- group: auth
  href: https://artifacts.apis.io/appnary-com/security/appnary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appnary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appnary.com/
- group: docs
  title: ''
  type: Documentation
  url: https://appnary.com/docs
- group: company
  title: ''
  type: About
  url: https://appnary.com/about
- group: company
  title: ''
  type: Blog
  url: https://appnary.com/blog
- group: operate
  title: ''
  type: Changelog
  url: https://appnary.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appnary.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appnary.com/terms
- group: commercial
  href: https://artifacts.apis.io/appnary-com/terms/appnary-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appnary-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appnary-com/privacy/appnary-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appnary-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are HTML without downloadable OpenAPI/AsyncAPI/GraphQL specs.
  evidence:
  - status: 200
    url: https://appnary.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Appnary builds simple, affordable Shopify apps that help independent merchants manage their stores without enterprise contracts. Their product suite includes Vigil for scanning theme scripts, Sync for catalog and order data transfer, and Backup for data protection. Founded in 2026, Appnary focuses on honest pricing, minimal configuration, and tools that solve real merchant problems.
image: https://appnary.com/vigil-app-icon.png
layout: provider
modified: '2026-11-01'
name: Appnary
nav: Providers
network: true
overview: 'Appnary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, Security, Data Sync, Backup, and App Development.


  Appnary''s developer surface includes changelog, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appnary-com/appnary-com-2026-12-08T192556.png
security:
- kind: domain-security
  name: Appnary Domain Security
  slug: appnary-com-domain-security
  summary_line: TLSv1.3
slug: appnary-com
tags:
- Shopify
- Security
- Data Sync
- Backup
- App Development
website: https://appnary.com/
---
