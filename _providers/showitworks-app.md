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
- description: API for uploading recordings and managing workflows via MCP integration.
  name: Show It Works API
  slug: show-it-works-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/showitworks-app/hosts/showitworks-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/showitworks-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/showitworks-app/vendors/showitworks-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/showitworks-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://showitworks.app/signin
- group: auth
  href: https://artifacts.apis.io/showitworks-app/security/showitworks-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/showitworks-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://showitworks.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://showitworks.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://showitworks.app/privacy
created: '2026-11-24'
description: Show It Works provides a platform that records and verifies AI agent workflows by capturing browser interactions, generating video proof of task completion, and storing recordings for later review. The service offers free plans, team collaboration features, and integrates with MCP to upload recordings securely without exposing credentials.
image: https://showitworks.app/opengraph-image?374297b8583f1674
layout: provider
modified: '2026-11-24'
name: Show It Works
nav: Providers
network: true
overview: Show It Works is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Video, Collaboration, and Platform.
random_paper: 2
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Show It Works Domain Security
  slug: showitworks-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: showitworks-app
tags:
- Artificial Intelligence
- Automation
- Video
- Collaboration
- Platform
website: https://showitworks.app/
---
