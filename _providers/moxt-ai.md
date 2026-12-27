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
    cli: half
    consent_identity: signal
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/moxt-ai/plans/moxt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moxt-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/moxt-ai/cli/moxt-ai-cli.yml
  title: ''
  type: CLI
  url: cli/moxt-ai-cli.yml
- group: other
  href: https://artifacts.apis.io/moxt-ai/hosts/moxt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moxt-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/moxt-ai/vendors/moxt-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moxt-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moxt.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moxt.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://moxt.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://moxt.ai/whats-new
- group: company
  title: ''
  type: Blog
  url: https://moxt.ai/blog
- group: auth
  href: https://artifacts.apis.io/moxt-ai/security/moxt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moxt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moxt.ai/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are JavaScript‑rendered and return HTML shells for spec URLs, preventing machine‑readable contracts.
  evidence:
  - status: 200
    url: https://moxt.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Moxt provides an AI-native platform that enables teams to build, orchestrate, and run multi‑agent workflows. It offers a suite of tools including AI teammates, mini‑apps, internal tools, and integrations, allowing users to automate complex tasks without writing extensive code. The platform emphasizes long‑running, autonomous agents, transparent credit‑based pricing, and a collaborative workspace for both human and AI participants.
image: https://static.moxtcontent.com/public/static-video/96340be6-a0af-42ec-8bb5-35b5eaed1e5a.jpeg
layout: provider
modified: '2026-11-18'
name: Moxt
nav: Providers
network: true
overview: 'Moxt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Automation, Collaboration, and Productivity.


  Moxt''s developer surface includes CLI, pricing, changelog, engineering blog, and 7 more developer resources.'
plans:
- name: Moxt Plans Pricing
  plan_count: 7
  slug: moxt-ai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 19.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moxt Domain Security
  slug: moxt-ai-domain-security
  summary_line: TLSv1.3
slug: moxt-ai
tags:
- Artificial Intelligence
- Platform
- Automation
- Collaboration
- Productivity
website: https://moxt.ai/
---
