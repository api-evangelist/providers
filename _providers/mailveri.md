---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MailVeri REST API provides email verification, bulk verification, balance checks, and webhook integration.
  name: MailVeri REST API
  slug: mailveri-rest-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mailveri/plans/mailveri-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailveri-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mailveri.com/security
- group: design
  href: https://artifacts.apis.io/mailveri/conformance/mailveri-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailveri-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailveri/llms/mailveri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailveri-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailveri/well-known/mailveri-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailveri-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailveri/hosts/mailveri-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailveri-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailveri/vendors/mailveri-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailveri-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailveri/packages/mailveri-packages.yml
  title: ''
  type: SDKs
  url: packages/mailveri-packages.yml
- group: build
  href: https://artifacts.apis.io/mailveri/packages/mailveri-packages.yml
  title: ''
  type: Packages
  url: packages/mailveri-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://app.mailveri.com/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailveri.com/terms
- group: auth
  title: ''
  type: Security
  url: https://mailveri.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailveri.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.mailveri.com/accounts/login/?next=/
- group: company
  title: ''
  type: Blog
  url: https://mailveri.com/blog
- group: auth
  href: https://artifacts.apis.io/mailveri/security/mailveri-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailveri-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailveri/security/mailveri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailveri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailveri.com
- group: docs
  title: ''
  type: Documentation
  url: https://mailveri.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mailveri.com/docs#sdks
- group: commercial
  title: ''
  type: Pricing
  url: https://mailveri.com/pricing
coverage:
  checked: '2026-12-05'
  detail: Documentation is served as HTML with a markdown alternative, but no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://mailveri.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: MailVeri provides a RESTful Email Verification API that enables developers to validate email addresses for deliverability, detect disposable or role-based emails, and assess risk scores. The service offers bulk verification, real-time checks, webhook notifications for status updates, and an AI-powered MCP assistant for integration guidance. Documentation includes quickstart guides, SDKs for multiple languages, and detailed usage examples.
image: https://mailveri.com/og/home.png
layout: provider
modified: '2026-12-05'
name: MailVeri
nav: Providers
network: true
overview: 'MailVeri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Verification, MCP, Webhook, and SDK.


  MailVeri''s developer surface includes engineering blog, documentation, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: MailVeri Plans Pricing
  plan_count: 10
  slug: mailveri-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 32.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailveri/mailveri-2026-12-08T225851.png
security:
- kind: domain-security
  name: MailVeri Domain Security
  slug: mailveri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MailVeri Trust Center
  slug: mailveri-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: mailveri
tags:
- Company
- Email Verification
- MCP
- Webhook
- SDK
website: https://mailveri.com
---
