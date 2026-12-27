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
  href: https://artifacts.apis.io/jampolls-com/hosts/jampolls-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jampolls-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jampolls-com/vendors/jampolls-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jampolls-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/jampolls-com/packages/jampolls-com-packages.yml
  title: ''
  type: SDKs
  url: packages/jampolls-com-packages.yml
- group: build
  href: https://artifacts.apis.io/jampolls-com/packages/jampolls-com-packages.yml
  title: ''
  type: Packages
  url: packages/jampolls-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jampolls.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jampolls.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.jampolls.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jampolls
- group: auth
  href: https://artifacts.apis.io/jampolls-com/security/jampolls-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jampolls-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jampolls.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI or other machine‑readable contract discovered despite probing homepage and common spec paths.
  evidence:
  - status: 404
    url: https://jampolls.com/openapi.json
  - status: 404
    url: https://jampolls.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jampolls provides a fast, real‑time platform for creating polls, surveys, and quizzes. Users can instantly gather audience insights, design interactive content, and share results. The service emphasizes ease of use, quick setup, and secure hosting, targeting businesses, educators, and event organizers seeking immediate feedback.
image: https://app.jampolls.com/opengraph-image.jpg?8d3874577ed7268b
layout: provider
modified: '2026-11-12'
name: Jampolls
nav: Providers
network: true
overview: Jampolls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Polls, Surveys, Real-Time, and Platform.
random_paper: 30
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jampolls-com/jampolls-com-2026-12-08T221558.png
security:
- kind: domain-security
  name: Jampolls Domain Security
  slug: jampolls-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jampolls-com
tags:
- Company
- Polls
- Surveys
- Real-Time
- Platform
website: https://jampolls.com/
---
