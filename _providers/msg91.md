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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Messaging API providing SMS, voice, email, WhatsApp, and OTP services.
  name: MSG91 API
  slug: msg91-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/msg91/mcp/msg91-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/msg91-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/msg91/plans/msg91-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/msg91-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/msg91/llms/msg91-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/msg91-llms.txt
- group: other
  href: https://artifacts.apis.io/msg91/hosts/msg91-hosts.yml
  title: ''
  type: Hosts
  url: hosts/msg91-hosts.yml
- group: other
  href: https://artifacts.apis.io/msg91/vendors/msg91-vendors.yml
  title: ''
  type: Vendors
  url: vendors/msg91-vendors.yml
- group: build
  href: https://artifacts.apis.io/msg91/packages/msg91-packages.yml
  title: ''
  type: SDKs
  url: packages/msg91-packages.yml
- group: build
  href: https://artifacts.apis.io/msg91/packages/msg91-packages.yml
  title: ''
  type: Packages
  url: packages/msg91-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://msg91.com/help/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://msg91.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://msg91.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://control.msg91.com/signin/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.msg91.com\\\
- group: auth
  href: https://artifacts.apis.io/msg91/security/msg91-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/msg91-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://msg91.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.msg91.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.msg91.com/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://msg91.com/signup
- group: operate
  title: ''
  type: Support
  url: https://msg91.com/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://msg91.com/pricing/hello
- group: commercial
  href: https://artifacts.apis.io/msg91/terms/msg91-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/msg91-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/msg91/privacy/msg91-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/msg91-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/msg91/eligibility/msg91-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/msg91-eligibility.yml
coverage:
  checked: '2026-10-14'
  detail: API documentation returns 403/404 for common OpenAPI URLs, no machine-readable spec found.
  evidence:
  - status: 403
    url: https://api.msg91.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: MSG91 provides a comprehensive cloud communications platform offering SMS, voice, email, WhatsApp, RCS, and OTP services. It enables businesses to engage customers across multiple channels via robust APIs, supporting dynamic messaging, campaign automation, and contact management. With global reach and high volume handling, MSG91 serves over 30,000 businesses worldwide, delivering reliable, scalable communication solutions for enterprises of all sizes.
image: https://msg91.com/assets/brand/favicon.svg
layout: provider
modified: '2026-10-13'
name: MSG91
nav: Providers
network: true
overview: 'MSG91 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Communications, Cloud, Messaging, and SMS.


  MSG91''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
plans:
- name: MSG91 Plans Pricing
  plan_count: 5
  slug: msg91-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 20.4
      score: 10.2
      weight: 0.15
    base: 30.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 7.1
  previous_composite: 29.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/msg91/msg91-2026-11-03T135912.png
security:
- kind: domain-security
  name: MSG91 Domain Security
  slug: msg91-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: msg91
tags:
- Communications
- Cloud
- Messaging
- SMS
website: https://msg91.com
---
