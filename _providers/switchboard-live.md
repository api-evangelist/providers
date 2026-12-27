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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Switchboard Live API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Switchboard Live API
  slug: switchboard-live-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/switchboard-live/rules/switchboard-live-rules.yml
  title: ''
  type: Spectral
  url: rules/switchboard-live-rules.yml
- group: design
  href: https://artifacts.apis.io/switchboard-live/vocabulary/switchboard-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/switchboard-live-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/switchboard-live/conformance/switchboard-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/switchboard-live-conformance.yml
- group: other
  href: https://artifacts.apis.io/switchboard-live/hosts/switchboard-live-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/switchboard-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/switchboard-live/vendors/switchboard-live-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/switchboard-live-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://switchboard.live/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.switchboard.live/
- group: operate
  title: ''
  type: Roadmap
  url: https://kb.switchboard.live/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://switchboard.live/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://switchboard.live/pricing
- group: start
  title: ''
  type: Login
  url: https://cloud.switchboard.live/connect/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://switchboard.live/tag/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://kb.switchboard.live/changelog
- group: company
  title: ''
  type: Blog
  url: https://switchboard.live/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.switchboard.live/swagger/index.html
- group: auth
  href: https://artifacts.apis.io/switchboard-live/security/switchboard-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchboard-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switchboard.live
coverage:
  checked: '2026-12-20'
  detail: Swagger UI is served but no OpenAPI spec is available at standard URLs
  evidence:
  - status: 200
    url: https://api.switchboard.live/swagger/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Switchboard Live provides a government‑approved live streaming management platform, enabling federal, state and local agencies to securely multistream video to social platforms. Available through a GSA Schedule contract, the service offers enterprise‑grade compliance, reliability, and support for public‑sector broadcasting needs.
image: https://cdn.prod.website-files.com/637b91d96f8fe0bf1f391c1c/64438e888452f1744f11b356_OG%20Image-min.png
layout: provider
modified: '2026-12-18'
name: Switchboard Live
nav: Providers
network: true
overview: 'Switchboard Live is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Live Streaming, Government, Video, Compliance, and Public Sector.


  The Switchboard Live catalog on APIs.io includes 1 Spectral governance ruleset.


  Switchboard Live''s developer surface includes support, pricing, getting-started guide, changelog, engineering blog, API reference, and 11 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Switchboard Live API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: switchboard-live-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.3
      score: 17.6
      weight: 0.15
    base: 25.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Switchboard Live Domain Security
  slug: switchboard-live-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: switchboard-live
tags:
- Live Streaming
- Government
- Video
- Compliance
- Public Sector
website: https://switchboard.live
---
