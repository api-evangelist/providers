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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/jadehosting-app/hosts/jadehosting-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jadehosting-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/jadehosting-app/vendors/jadehosting-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jadehosting-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jadehosting.app/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://jadehosting.app/login
- group: auth
  href: https://artifacts.apis.io/jadehosting-app/security/jadehosting-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jadehosting-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jadehosting.app/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.jadehosting.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jade Hosting offers a general hosting platform that lets users deploy projects online without configuration. It supports all programming languages, compiled applications, and various file types up to 200 MB. The service integrates with major cloud providers like AWS, Microsoft Azure, and Google Cloud, and provides a drag‑and‑drop interface for easy container deployment.
image: https://jadehosting.app/embed.jpg
layout: provider
modified: '2026-11-12'
name: Jade Hosting
nav: Providers
network: true
overview: Jade Hosting is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Cloud, Deployment, Platform, and Free.
random_paper: 14
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jade Hosting Domain Security
  slug: jadehosting-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jadehosting-app
tags:
- Hosting
- Cloud
- Deployment
- Platform
- Free
website: https://jadehosting.app/
---
