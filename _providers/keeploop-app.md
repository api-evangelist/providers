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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keeploop provides a macOS menu‑bar application integrating AI assistants; the API surface is not publicly documented.
  name: Keeploop API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/keeploop-app/plans/keeploop-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keeploop-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/keeploop-app/llms/keeploop-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keeploop-app-llms.txt
- group: other
  href: https://artifacts.apis.io/keeploop-app/hosts/keeploop-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keeploop-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/keeploop-app/vendors/keeploop-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keeploop-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keeploop.app/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://keeploop.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://keeploop.app/your-ai-apps
- group: auth
  href: https://artifacts.apis.io/keeploop-app/security/keeploop-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keeploop-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keeploop.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://keeploop.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://keeploop.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keeploop.app/privacy-first
- group: auth
  title: ''
  type: Security
  url: https://keeploop.app/security
created: '2026-11-13'
description: Keeploop is a macOS menu‑bar application that connects popular AI assistants such as Claude, ChatGPT, Codex, and Cursor to your personal data sources – Mail, Calendar, Messages, Notes, Slack, and Contacts. It lets you control what each AI can see or act on, keeping your privacy first while enabling powerful automation across your workflow. The app runs locally, stores data on your device, and offers a free version with optional Pro features for multiple Macs.
image: https://keeploop.app/assets/og-image.png
layout: provider
modified: '2026-11-13'
name: Keeploop
nav: Providers
network: true
overview: 'Keeploop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, macOS, Productivity, Privacy, and Integration.


  Keeploop''s developer surface includes changelog, getting-started guide, pricing, support, and 9 more developer resources.'
plans:
- name: Keeploop Plans Pricing
  plan_count: 2
  slug: keeploop-app-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keeploop-app/keeploop-app-2026-12-08T222559.png
security:
- kind: domain-security
  name: Keeploop Domain Security
  slug: keeploop-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keeploop-app
tags:
- Artificial Intelligence
- macOS
- Productivity
- Privacy
- Integration
website: https://keeploop.app/
---
