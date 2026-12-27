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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lessmeeting-com/plans/lessmeeting-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lessmeeting-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lessmeeting-com/llms/lessmeeting-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lessmeeting-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lessmeeting-com/well-known/lessmeeting-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lessmeeting-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lessmeeting-com/hosts/lessmeeting-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lessmeeting-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lessmeeting-com/vendors/lessmeeting-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lessmeeting-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://lessmeeting.com/help/
- group: start
  title: ''
  type: Login
  url: https://app.lessmeeting.com/login/
- group: company
  title: ''
  type: Blog
  url: https://lessmeeting.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LessMeeting
- group: auth
  href: https://artifacts.apis.io/lessmeeting-com/security/lessmeeting-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lessmeeting-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lessmeeting.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://lessmeeting.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lessmeeting.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lessmeeting.com/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.lessmeeting.com/mcp
  - status: 200
    url: https://lessmeeting.com/
  reason: partner-login
  state: gated
created: '2026-11-15'
description: Less Meeting provides a meeting agenda and action‑item tracking platform that integrates with calendar tools like Microsoft 365 and Google Workspace. It automates agenda timing, captures decisions, and follows up on action items with reminders. The service also offers meeting cost analytics, KPI tracking, and AI‑assisted meeting assistants (MCP). It targets leadership teams, project managers, and sales managers, offering a free trial and tiered pricing plans.
image: https://lessmeeting.com/_astro/og-card.DcAjGuKY_1re8Rv.jpeg
layout: provider
modified: '2026-11-15'
name: Less Meeting
nav: Providers
network: true
overview: 'Less Meeting is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Meeting, Productivity, Agenda, Action Items, and KPI Tracking.


  Less Meeting''s developer surface includes support, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Less Meeting Plans Pricing
  plan_count: 4
  slug: lessmeeting-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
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
screenshot: https://apis.io/screenshots/lessmeeting-com/lessmeeting-com-2026-12-08T224433.png
security:
- kind: domain-security
  name: Less Meeting Domain Security
  slug: lessmeeting-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lessmeeting-com
tags:
- Meeting
- Productivity
- Agenda
- Action Items
- KPI Tracking
website: https://lessmeeting.com/
---
