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
- description: API for Clickpad virtual receptionist platform as described on the Getting Started page.
  name: Clickpad API
  slug: clickpad-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/clickpad/plans/clickpad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clickpad-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/clickpad/llms/clickpad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickpad-llms.txt
- group: other
  href: https://artifacts.apis.io/clickpad/hosts/clickpad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickpad-hosts.yml
- group: other
  href: https://artifacts.apis.io/clickpad/vendors/clickpad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clickpad-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clickpad.com/terms
- group: operate
  title: ''
  type: Support
  url: https://clickpad.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clickpad.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://clickpad.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://clickpad.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://clickpad.com/features/get-found
- group: auth
  href: https://artifacts.apis.io/clickpad/security/clickpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickpad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clickpad.com
coverage:
  checked: '2026-12-14'
  detail: Start page renders via JavaScript, no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://clickpad.com/start
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Clickpad provides an AI-powered virtual receptionist platform for local businesses, enabling automated call handling, appointment scheduling, and customer engagement through voice and chat interfaces. The service integrates with existing phone systems and CRM tools, offering customizable greetings, intelligent routing, and analytics to improve customer experience and operational efficiency. Clickpad’s solution is designed for small to medium enterprises seeking to modernize their front‑desk communications without extensive technical overhead.
image: https://clickpad.com/assets/media/clickpad/og/home.jpg?v=cf51b22b2a
layout: provider
modified: '2026-12-14'
name: Clickpad
nav: Providers
network: true
overview: 'Clickpad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Virtual Receptionist, Small Business, and Communications.


  Clickpad''s developer surface includes support, pricing, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Clickpad Plans Pricing
  plan_count: 3
  slug: clickpad-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clickpad Domain Security
  slug: clickpad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clickpad
tags:
- Company
- Artificial Intelligence
- Virtual Receptionist
- Small Business
- Communications
website: https://clickpad.com
---
