---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
- description: Roomtone API provides endpoints for transcription and note generation as described in the developer portal.
  name: Roomtone API
  slug: roomtone-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/roomtone-io/plans/roomtone-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roomtone-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/roomtone-io/authentication/roomtone-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roomtone-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/roomtone-io/llms/roomtone-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roomtone-io-llms.txt
- group: other
  href: https://artifacts.apis.io/roomtone-io/hosts/roomtone-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roomtone-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/roomtone-io/vendors/roomtone-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roomtone-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/roomtone-io/packages/roomtone-io-packages.yml
  title: ''
  type: SDKs
  url: packages/roomtone-io-packages.yml
- group: build
  href: https://artifacts.apis.io/roomtone-io/packages/roomtone-io-packages.yml
  title: ''
  type: Packages
  url: packages/roomtone-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/roomtone-io/security/roomtone-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomtone-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roomtone.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roomtone.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://roomtone.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://roomtone.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://roomtone.io/developers
- group: operate
  title: ''
  type: Support
  url: https://roomtone.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roomtone.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roomtone.io/terms
coverage:
  detail: Developer portal pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://roomtone.io/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Roomtone provides AI-powered meeting notes, automatically recording audio from rooms, calls, or site visits and delivering summarized transcripts, action items, and decisions. The service offers a free tier with 30 minutes of transcription per month, supports iPhone/iPad apps, and integrates with Zoom. It targets teams, sales calls, interviews, and legal professionals, emphasizing privacy by deleting audio after transcription and not using data for model training.
image: https://roomtone.io/og.png
layout: provider
modified: '2026-11-23'
name: Roomtone
nav: Providers
network: true
overview: 'Roomtone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Meeting Notes, Meeting Recorder, Transcription, and iPhone App.


  Roomtone''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
plans:
- name: Roomtone Plans Pricing
  plan_count: 4
  slug: roomtone-io-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 26.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 26.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Roomtone Authentication
  slug: roomtone-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Roomtone Domain Security
  slug: roomtone-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: roomtone-io
tags:
- AI Meeting Notes
- Meeting Recorder
- Transcription
- iPhone App
website: https://roomtone.io/
---
