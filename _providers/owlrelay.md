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
api_count: 1
apis:
- description: OwlRelay provides an email-to-HTTP service with webhook integration, allowing developers to trigger webhooks via generated email addresses.
  name: OwlRelay API
  slug: owlrelay-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/owlrelay/conformance/owlrelay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/owlrelay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/owlrelay/well-known/owlrelay-bsky-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/owlrelay-bsky-security.txt
- group: agent
  href: https://artifacts.apis.io/owlrelay/well-known/owlrelay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owlrelay-well-known.yml
- group: other
  href: https://artifacts.apis.io/owlrelay/hosts/owlrelay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/owlrelay-hosts.yml
- group: other
  href: https://artifacts.apis.io/owlrelay/vendors/owlrelay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/owlrelay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/owlrelay/security/owlrelay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owlrelay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://owlrelay.email/
- group: docs
  title: ''
  type: Documentation
  url: https://owlrelay.email/
- group: commercial
  title: ''
  type: Pricing
  url: https://owlrelay.email/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://owlrelay.email/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://owlrelay.email/privacy
- group: operate
  title: ''
  type: Community
  url: https://github.com/papra-hq/owlrelay
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/8UPjzsrBNF
- group: operate
  title: ''
  type: Community
  url: https://bsky.app/profile/owlrelay.email
- group: commercial
  href: https://artifacts.apis.io/owlrelay/terms/owlrelay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/owlrelay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/owlrelay/privacy/owlrelay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/owlrelay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/owlrelay/eligibility/owlrelay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/owlrelay-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation site is a JavaScript-rendered SPA, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://owlrelay.email/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: OwlRelay provides an open-source solution that converts incoming emails into HTTP requests, enabling developers to trigger webhooks and integrate email-driven workflows. Users can create unique email addresses that forward messages, including attachments, to specified endpoints, facilitating automation with services like Zapier, n8n, and custom APIs. The platform offers a self-hosted option and a hosted SaaS, focusing on simplicity, privacy, and extensibility for developers building email-triggered integrations.
image: https://owlrelay.email/og-image.png
layout: provider
modified: '2026-10-27'
name: OwlRelay
nav: Providers
network: true
overview: 'OwlRelay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Webhook, Open Source, and Automation.


  OwlRelay''s developer surface includes documentation, pricing, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owlrelay/owlrelay-2026-11-03T140824.png
security:
- kind: domain-security
  name: OwlRelay Domain Security
  slug: owlrelay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: owlrelay
tags:
- Company
- Email
- Webhook
- Open Source
- Automation
website: https://owlrelay.email/
---
