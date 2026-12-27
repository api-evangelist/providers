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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/busymail-app/well-known/busymail-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/busymail-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/busymail-app/hosts/busymail-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/busymail-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/busymail-app/vendors/busymail-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/busymail-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://busymail.app/terms
- group: operate
  title: ''
  type: Support
  url: https://busymail.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://busymail.app/privacy
- group: company
  title: ''
  type: Blog
  url: https://busymail.app/blog
- group: auth
  href: https://artifacts.apis.io/busymail-app/security/busymail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/busymail-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://busymail.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://busymail.app/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://busymail.app/signup
- group: other
  title: ''
  type: Download
  url: https://busymail.app/download
- group: commercial
  href: https://artifacts.apis.io/busymail-app/terms/busymail-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/busymail-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/busymail-app/privacy/busymail-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/busymail-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/busymail-app/eligibility/busymail-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/busymail-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/busymail-app/ai-preferences/busymail-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/busymail-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/busymail-app/data-license/busymail-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/busymail-app-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No public API documentation or machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.busymail.app/openapi.json
  - status: 404
    url: https://dl.busymail.app/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: Busymail is an AI‑enhanced email client that connects to Gmail, Yahoo and any IMAP server, reads your inbox and surfaces actionable items such as replies, bills and travel details. It offers a 14‑day free trial, then $15 /month with a refund guarantee.
image: https://busymail.app/og-image.png
layout: provider
modified: '2026-11-03'
name: Busymail
nav: Providers
network: true
overview: 'Busymail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Productivity, Software-as-a-Service, and IMAP.


  Busymail''s developer surface includes support, engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Busymail Domain Security
  slug: busymail-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: busymail-app
tags:
- Email
- Artificial Intelligence
- Productivity
- Software-as-a-Service
- IMAP
- Company
website: https://busymail.app/
---
