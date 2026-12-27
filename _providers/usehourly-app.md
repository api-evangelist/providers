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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: UseHourly provides a time tracking and invoicing platform.
  name: UseHourly API
  slug: usehourly-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/Zontak-LLC/usehourly/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/usehourly-app/well-known/usehourly-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usehourly-app-security.txt
- group: agent
  href: https://artifacts.apis.io/usehourly-app/well-known/usehourly-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usehourly-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/usehourly-app/hosts/usehourly-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usehourly-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/usehourly-app/vendors/usehourly-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usehourly-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://usehourly.app/auth/v2/login
- group: auth
  href: https://artifacts.apis.io/usehourly-app/security/usehourly-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usehourly-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usehourly-app/security/usehourly-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usehourly-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usehourly.app/
- group: docs
  title: ''
  type: Documentation
  url: https://usehourly.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usehourly.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usehourly.app/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://usehourly.app/api/mcp
  - status: 200
    url: https://usehourly.app/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: UseHourly provides an intuitive, free time‑tracking platform designed for AI assistants and human users alike. It lets users log work in natural language, automatically generates timesheets, invoices, and tax summaries, and offers a built‑in MCP server for seamless integration with Claude, ChatGPT, Cursor, and other assistants. The service is open‑source, ad‑free, and includes a mobile app, demo mode, and robust support features.
image: https://usehourly.app/opengraph-image.png
layout: provider
modified: '2026-11-27'
name: UseHourly
nav: Providers
network: true
overview: 'UseHourly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Invoicing, and Open Source.


  UseHourly''s developer surface includes documentation and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 14.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UseHourly Domain Security
  slug: usehourly-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UseHourly Vulnerability Disclosure
  slug: usehourly-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usehourly-app
tags:
- Time Tracking
- Invoicing
- Open Source
website: https://usehourly.app/
---
