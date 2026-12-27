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
  href: https://artifacts.apis.io/odichat-app/hosts/odichat-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odichat-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/odichat-app/vendors/odichat-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odichat-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odichat.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odichat.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odichat
- group: auth
  href: https://artifacts.apis.io/odichat-app/security/odichat-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odichat-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odichat.app/
- group: company
  title: ''
  type: Blog
  url: https://odichat.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://odichat.app/#precios
- group: operate
  title: ''
  type: Support
  url: https://odichat.app/#faq
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.odichat.app
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec could be retrieved.
  evidence:
  - status: 200
    url: https://portal.odichat.app
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Odichat is a Meta Tech Provider that connects businesses to the official WhatsApp Business API and other channels like Instagram, Facebook, TikTok, Telegram, and email. It offers a shared inbox, sales pipeline, and AI integration, enabling multi‑branch operations, call support, and customizable integrations for seamless customer communication.
image: https://odichat.app/og.png
layout: provider
modified: '2026-11-19'
name: Odichat
nav: Providers
network: true
overview: 'Odichat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, CRM, WhatsApp, Business, and Artificial Intelligence.


  Odichat''s developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odichat Domain Security
  slug: odichat-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: odichat-app
tags:
- Messaging
- CRM
- WhatsApp
- Business
- Artificial Intelligence
website: https://odichat.app/
---
