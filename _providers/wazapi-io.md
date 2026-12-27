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
  band: agent-ready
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unified messaging API for WhatsApp, Instagram and Facebook communications.
  name: Wazapi API
  slug: wazapi-api
artifact_total: 4
asyncapis:
- description: ''
  name: Wazapi Io Webhooks
  slug: wazapi-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/wazapi-io/plans/wazapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wazapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wazapi-io/asyncapi/wazapi-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wazapi-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/wazapi-io/changelog/wazapi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wazapi-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/wazapi-io/llms/wazapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wazapi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wazapi-io/well-known/wazapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wazapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wazapi-io/hosts/wazapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wazapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wazapi-io/vendors/wazapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wazapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/wazapi-io/packages/wazapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/wazapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/wazapi-io/packages/wazapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/wazapi-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wazapi.io/terms
- group: auth
  title: ''
  type: Security
  url: https://wazapi.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://wazapi.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wazapi.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://wazapi.io/press
- group: start
  title: ''
  type: Login
  url: https://wazapi.io/login
- group: company
  title: ''
  type: Blog
  url: https://wazapi.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://doc.wazapi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.wazapi.io\&quot;&gt;doc.wazapi.io&lt;/a&gt;
- group: docs
  title: ''
  type: APIReference
  url: https://wazapi.io/changelog
- group: auth
  href: https://artifacts.apis.io/wazapi-io/security/wazapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wazapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wazapi.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://wazapi.io/mcp
  - status: 200
    url: https://wazapi.io/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Wazapi provides a unified platform to centralize WhatsApp, Instagram and Facebook communications for growing teams. It offers advanced chatbots, integrated CRM, real‑time reporting, and multi‑channel inboxes, with free trial and no credit‑card required. The service complies with LGPD, stores data in São Paulo, and supports AI‑assisted responses.
image: https://wazapi.io/og/home.png
layout: provider
modified: '2026-11-28'
name: Wazapi
nav: Providers
network: true
overview: 'Wazapi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, CRM, Automation, and Artificial Intelligence.


  The Wazapi catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Wazapi''s developer surface includes changelog, engineering blog, documentation, API reference, and 17 more developer resources.'
plans:
- name: Wazapi Plans Pricing
  plan_count: 3
  slug: wazapi-io-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 37.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wazapi Domain Security
  slug: wazapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wazapi-io
tags:
- Company
- Messaging
- CRM
- Automation
- Artificial Intelligence
website: https://wazapi.io/
---
