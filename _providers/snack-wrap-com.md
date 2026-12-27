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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BCD provides AI‑enabled remote computer control with endpoints for file organization, command execution, document summarization, spreadsheet editing, and video subtitle addition.
  name: BCD API
  slug: bcd-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/snack-wrap-com/plans/snack-wrap-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snack-wrap-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/snack-wrap-com/llms/snack-wrap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snack-wrap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snack-wrap-com/well-known/snack-wrap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snack-wrap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snack-wrap-com/hosts/snack-wrap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snack-wrap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snack-wrap-com/vendors/snack-wrap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snack-wrap-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://bcd.snack-wrap.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://bcd.snack-wrap.com/news
- group: start
  title: ''
  type: Login
  url: https://bcd.snack-wrap.com/login
- group: auth
  href: https://artifacts.apis.io/snack-wrap-com/security/snack-wrap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snack-wrap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snack-wrap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bcd.snack-wrap.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://bcd.snack-wrap.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://bcd.snack-wrap.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bcd.snack-wrap.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bcd.snack-wrap.com/terms
coverage:
  checked: '2026-11-25'
  detail: Pricing page is a JavaScript‑rendered SPA, no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://bcd.snack-wrap.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Snack Wrap (operating the BCD service) provides a remote AI‑enabled computer connector that lets large language models like ChatGPT, Claude, and Codex securely access and control a user’s Mac, Windows or Linux machine. Users can organize files, run commands, summarize documents, edit spreadsheets, add video subtitles and more, all via natural language prompts. The platform offers a free tier with 20,000 tool calls per month and paid plans starting at $7.99 for additional computers and unlimited calls. BCD emphasizes security with read‑only defaults, explicit per‑device approvals, and isolated sessions, while telemetry excludes file contents. The service is accessible through AI plugin directories and supports integration with major AI assistants.
image: https://bcd.snack-wrap.com/assets/og-en.jpg?v=2
layout: provider
modified: '2026-11-24'
name: Snack Wrap
nav: Providers
network: true
overview: 'Snack Wrap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Snack Wrap''s developer surface includes documentation, pricing, support, and 12 more developer resources.'
plans:
- name: Snack Wrap Plans Pricing
  plan_count: 5
  slug: snack-wrap-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 22.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.93
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snack Wrap Domain Security
  slug: snack-wrap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snack-wrap-com
tags:
- Company
website: https://snack-wrap.com/
---
