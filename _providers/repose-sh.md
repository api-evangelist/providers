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
- description: Repose uptime monitoring API
  name: Repose API
  slug: repose-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/repose-sh/plans/repose-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repose-sh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/repose-sh/changelog/repose-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/repose-sh-changelog.yml
- group: agent
  href: https://artifacts.apis.io/repose-sh/llms/repose-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repose-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/repose-sh/hosts/repose-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repose-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/repose-sh/vendors/repose-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/repose-sh-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://repose.sh/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://repose.sh/changelog
- group: auth
  href: https://artifacts.apis.io/repose-sh/security/repose-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repose-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repose.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://repose.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://repose.sh/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repose.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repose.sh/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://repose.sh/status/repose-BeBW
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://repose.sh/api/graphql
  - status: 401
    url: https://repose.sh/api/mcp
  - status: 200
    url: https://repose.sh/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Repose provides uptime monitoring that avoids false alarms by requiring consensus from three global probes before paging. Built by a solo developer in the Netherlands, it offers a free tier with 25 monitors, transparent incident logs, and a focus on trust, calm, and AI‑assisted quiet labor. The service includes status pages, on‑call rotations, and integrates with Slack, Discord, Teams, email, or webhooks.
image: https://repose.sh/og.png
layout: provider
modified: '2026-11-23'
name: Repose
nav: Providers
network: true
overview: 'Repose is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Uptime, Software-as-a-Service, and Open Source.


  Repose''s developer surface includes changelog, documentation, pricing, and 11 more developer resources.'
plans:
- name: Repose Plans Pricing
  plan_count: 5
  slug: repose-sh-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Repose Domain Security
  slug: repose-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: repose-sh
tags:
- Monitoring
- Uptime
- Software-as-a-Service
- Open Source
website: https://repose.sh/
---
