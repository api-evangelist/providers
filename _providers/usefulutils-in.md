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
- description: API for Useful Utilities services as described on the company website.
  name: Useful Utilities API
  slug: useful-utilities-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/usefulutils-in/llms/usefulutils-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usefulutils-in-llms.txt
- group: other
  href: https://artifacts.apis.io/usefulutils-in/hosts/usefulutils-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usefulutils-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/usefulutils-in/vendors/usefulutils-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usefulutils-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usefulutils.in/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usefulutils.in/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/usefulutils-in/security/usefulutils-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usefulutils-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usefulutils.in/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://usefulutils.in/api/mcp
  - status: 403
    url: https://www.usefulutils.in/mcp
  - status: 200
    url: https://usefulutils.in/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Useful Utilities provides a collection of free online web utility tools for developers and power users. Offering networking, text, image, time, PDF, and security utilities, the platform operates offline-first with no signup required. It aims to simplify everyday tasks through a browser-based interface.
image: https://www.usefulutils.in/previews/og-image.png
layout: provider
modified: '2026-11-27'
name: Useful Utilities
nav: Providers
network: true
overview: Useful Utilities is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Utilities, Free, Online, Developer Tools, and No Sign Up.
random_paper: 1
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Useful Utilities Domain Security
  slug: usefulutils-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usefulutils-in
tags:
- Utilities
- Free
- Online
- Developer Tools
- No Sign Up
website: https://usefulutils.in/
---
