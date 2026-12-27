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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Custom API for Fanplayr as documented in the Verada Docs API Reference.
  name: Fanplayr Custom API
  slug: fanplayr-custom-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fanplayr/authentication/fanplayr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fanplayr-authentication.yml
- group: other
  href: https://artifacts.apis.io/fanplayr/hosts/fanplayr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fanplayr-hosts.yml
- group: other
  href: https://artifacts.apis.io/fanplayr/vendors/fanplayr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fanplayr-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.verada.ai/privacy-id/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.verada.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verada.ai/portal/creative/getting-started
- group: auth
  href: https://artifacts.apis.io/fanplayr/security/fanplayr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanplayr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verada.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verada.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verada.ai
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://docs.verada.ai/mcp
  - status: 403
    url: https://cia.verada.ai/mcp
  - status: 200
    url: https://verada.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fanplayr provides a mobile advertising platform that helps app developers acquire users and monetize their apps through targeted ad campaigns. The service offers a suite of APIs for campaign management, reporting, and user segmentation, enabling integration with mobile apps to deliver personalized ads and track performance metrics. Fanplayr focuses on delivering high-quality, brand-safe ad inventory and detailed analytics to optimize user acquisition and revenue generation for developers.
image: https://framerusercontent.com/assets/iySrC85OB1CFeku6H9APxAgT4.jpg
layout: provider
modified: '2026-12-01'
name: Fanplayr
nav: Providers
network: true
overview: 'Fanplayr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Mobile, Marketing, Analytics, and SDK.


  Fanplayr''s developer surface includes authentication, getting-started guide, documentation, API reference, and 6 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fanplayr Authentication
  slug: fanplayr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fanplayr Domain Security
  slug: fanplayr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fanplayr
tags:
- Advertising
- Mobile
- Marketing
- Analytics
- SDK
website: https://verada.ai
---
