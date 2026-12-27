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
- description: FreeScout provides a REST API and webhooks for integration with its help desk platform.
  name: FreeScout API
  slug: freescout-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/freescout/hosts/freescout-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freescout-hosts.yml
- group: other
  href: https://artifacts.apis.io/freescout/vendors/freescout-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freescout-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freescout.net/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://freescout.net/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freescout.net/legal/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/freescout-helpdesk/freescout/wiki/Releases
- group: company
  title: ''
  type: Blog
  url: https://freescout.net/blog/category/news/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.freescout.net/
- group: auth
  href: https://artifacts.apis.io/freescout/security/freescout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freescout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freescout.net/
- group: commercial
  href: https://artifacts.apis.io/freescout/terms/freescout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freescout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freescout/privacy/freescout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freescout-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/freescout/data-license/freescout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freescout-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: The provider's website lists an API page but no OpenAPI or other machine‑readable contract is publicly available.
  evidence:
  - status: 200
    url: https://freescout.net/module/api-webhooks/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: FreeScout is an open-source help desk and shared inbox solution built with PHP (Laravel). It offers omnichannel support via email, WhatsApp, Telegram, Facebook, Slack, live chat, and more. Features include AI‑powered assistance, unlimited agents, multi‑language UI, SAML SSO, OAuth for Microsoft 365 and Google Workspace, web‑push notifications, and extensive integrations via Zapier, Make, and custom modules. The platform is self‑hosted, privacy‑focused, and includes a REST API and webhooks for automation.
layout: provider
modified: '2026-10-26'
name: FreeScout
nav: Providers
network: true
overview: 'FreeScout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Help Desk, Open Source, PHP, and Laravel.


  FreeScout''s developer surface includes changelog, engineering blog, documentation, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 23.8
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freescout/freescout-2026-11-03T132332.png
security:
- kind: domain-security
  name: FreeScout Domain Security
  slug: freescout-domain-security
  summary_line: TLSv1.3 · HSTS
slug: freescout
tags:
- Company
- Help Desk
- Open Source
- PHP
- Laravel
website: https://freescout.net/
---
