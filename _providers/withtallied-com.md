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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/withtallied-com/plans/withtallied-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withtallied-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/withtallied-com/llms/withtallied-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withtallied-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/withtallied-com/well-known/withtallied-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withtallied-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withtallied-com/hosts/withtallied-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withtallied-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withtallied-com/vendors/withtallied-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withtallied-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://withtallied.com/oauth/login
- group: auth
  href: https://artifacts.apis.io/withtallied-com/security/withtallied-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withtallied-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withtallied.com/
- group: docs
  title: ''
  type: Documentation
  url: https://withtallied.com/docs
- group: operate
  title: ''
  type: Support
  url: https://withtallied.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withtallied.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withtallied.com/terms
- group: auth
  href: https://artifacts.apis.io/withtallied-com/security/withtallied-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withtallied-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withtallied.com/
- group: docs
  title: ''
  type: Documentation
  url: https://withtallied.com/docs
- group: operate
  title: ''
  type: Support
  url: https://withtallied.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withtallied.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withtallied.com/terms
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://withtallied.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Tallied provides an AI‑driven time‑tracking and invoicing solution that lets users log work directly from chat interfaces. By connecting to calendars, version‑control commits, and project management tools, Tallied automatically reconstructs work sessions, calculates billable hours, and generates invoices with optional Stripe payment links. The platform offers a free tier with unlimited time entries for a single client and supports multiple AI assistants such as Claude and ChatGPT via a simple MCP connector URL.
layout: provider
modified: '2026-11-28'
name: Tallied
nav: Providers
network: true
overview: 'Tallied is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Invoicing, Artificial Intelligence, Productivity, and Software-as-a-Service.


  Tallied''s developer surface includes documentation, support, and 16 more developer resources.'
plans:
- name: Tallied Plans Pricing
  plan_count: 3
  slug: withtallied-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: unknown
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
  name: Tallied Domain Security
  slug: withtallied-com-domain-security
  summary_line: TLSv1.3
slug: withtallied-com
tags:
- Time Tracking
- Invoicing
- Artificial Intelligence
- Productivity
- Software-as-a-Service
website: https://withtallied.com/
---
