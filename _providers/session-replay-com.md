---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation page for Session Replay, accessible at https://session-replay.com/api/docs
  name: Session Replay API
  slug: session-replay-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/session-replay-com/plans/session-replay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/session-replay-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://session-replay.com/security
- group: design
  href: https://artifacts.apis.io/session-replay-com/conformance/session-replay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/session-replay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/session-replay-com/well-known/session-replay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/session-replay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/session-replay-com/hosts/session-replay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/session-replay-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://session-replay.com/terms
- group: auth
  title: ''
  type: Security
  url: https://session-replay.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://session-replay.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://session-replay.com/pricing
- group: start
  title: ''
  type: Login
  url: https://session-replay.com/users/login
- group: docs
  title: ''
  type: Documentation
  url: https://session-replay.com/api/docs
- group: company
  title: ''
  type: Blog
  url: https://session-replay.com/blog
- group: auth
  href: https://artifacts.apis.io/session-replay-com/security/session-replay-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/session-replay-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/session-replay-com/security/session-replay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/session-replay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/session-replay-com/security/session-replay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/session-replay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://session-replay.com/
coverage:
  checked: '2026-11-24'
  detail: API docs at https://session-replay.com/api/docs load a JavaScript Redoc UI without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://session-replay.com/api/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Session Replay provides a bug‑reporting platform that captures screenshots, video recordings, console logs, network activity and environment details in a single shareable link. It helps QA engineers, developers, product managers and support teams reproduce issues faster without requiring users to fill out forms or create accounts. The service offers a Chrome extension, integrations with issue trackers, and a dashboard for managing reports across domains.
image: https://session-replay.com/assets/social/default-2e9de6a0e4fa404c315699cefd240146bdee68355183432de80d397e110a5c32.jpg
layout: provider
modified: '2026-11-24'
name: Session Replay
nav: Providers
network: true
overview: 'Session Replay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bug Reporting, QA, Developer Tools, and Chrome Extension.


  Session Replay''s developer surface includes pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Session Replay Plans Pricing
  plan_count: 4
  slug: session-replay-com-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Session Replay Domain Security
  slug: session-replay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Session Replay Vulnerability Disclosure
  slug: session-replay-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Session Replay Trust Center
  slug: session-replay-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: session-replay-com
tags:
- Company
- Bug Reporting
- QA
- Developer Tools
- Chrome Extension
website: https://session-replay.com/
---
