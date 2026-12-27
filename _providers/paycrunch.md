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
  href: https://artifacts.apis.io/paycrunch/hosts/paycrunch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paycrunch-hosts.yml
- group: auth
  href: https://artifacts.apis.io/paycrunch/security/paycrunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paycrunch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paycrunch.in
coverage:
  checked: '2026-12-23'
  detail: PayCrunch's YC listing and archived paycrunch.in pages (home, about-us, blog, privacy-policy) describe only a consumer UPI credit app for students with no developer section, and the live paycrunch.in (Webflow) and www.paycrunch.in hosts both fail the TLS handshake.
  evidence:
  - status: tls-handshake-failure
    url: https://paycrunch.in
  - status: tls-handshake-failure
    url: https://www.paycrunch.in
  - status: 301
    url: http://paycrunch.in
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'PayCrunch is a Bengaluru, India fintech startup from the Y Combinator Winter 2022 batch that built a UPI-based credit product for college students, letting them pay on credit through UPI and repay on a monthly cycle. It ships as a consumer app only: no public API, developer portal, SDK, webhooks or machine-readable contract was found, and on 2026-12-23 both paycrunch.in and www.paycrunch.in failed the TLS handshake.'
layout: provider
modified: '2026-12-23'
name: PayCrunch
nav: Providers
network: true
overview: PayCrunch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Credit, Fintech, and UPI.
random_paper: 13
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.73
      facet: regulatory
      mean: 19.5
      score: 1.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PayCrunch Domain Security
  slug: paycrunch-domain-security
  summary_line: no transport/DNS hardening detected
slug: paycrunch
tags:
- Company
- Payments
- Credit
- Fintech
- UPI
- Students
- India
website: https://paycrunch.in
---
