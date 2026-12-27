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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Dive Kit mobile app features as documented.
  name: Dive Kit API
  slug: dive-kit-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/divekit-app/changelog/divekit-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/divekit-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/divekit-app/llms/divekit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/divekit-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/divekit-app/well-known/divekit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/divekit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/divekit-app/hosts/divekit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/divekit-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/divekit-app/vendors/divekit-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/divekit-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://divekit.app/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://divekit.app/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://divekit.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://divekit.app/docs
- group: auth
  href: https://artifacts.apis.io/divekit-app/security/divekit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divekit-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://divekit.app/
- group: docs
  title: ''
  type: Documentation
  url: https://divekit.app/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://divekit.app/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://divekit.app/blog/
- group: operate
  title: ''
  type: Changelog
  url: https://divekit.app/changelog/
coverage:
  checked: '2026-11-06'
  detail: Documentation pages exist but provide no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://divekit.app/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Dive Kit provides a comprehensive decompression planner and a suite of free dive tools for technical divers on iOS and Android. Featuring Bühlmann ZH‑L16C, gradient factors, CCR planning, bailout schedules, gas mixing calculators, and offline access, the app supports both free and paid features while offering detailed dive‑profile graphs, plan sharing via links or QR codes, and extensive documentation for divers of all skill levels.
image: https://divekit.app/og/default.png
layout: provider
modified: '2026-11-06'
name: Dive Kit
nav: Providers
network: true
overview: 'Dive Kit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diving, Decompression, Mobile App, and Tools.


  Dive Kit''s developer surface includes changelog, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.7
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 15.7
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Dive Kit Domain Security
  slug: divekit-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: divekit-app
tags:
- Company
- Diving
- Decompression
- Mobile App
- Tools
website: https://divekit.app/
---
