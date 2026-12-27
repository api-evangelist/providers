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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/shippebble-com/llms/shippebble-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shippebble-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shippebble-com/well-known/shippebble-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shippebble-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shippebble-com/hosts/shippebble-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shippebble-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shippebble-com/security/shippebble-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippebble-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shippebble.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://shippebble.com/welcome
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI/AsyncAPI spec was found.
  evidence:
  - status: 404
    url: https://shippebble.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Pebble provides AI‑powered internal tooling platform that lets operations teams build, share, and run custom tools without writing code or managing credentials. Users describe a desired workflow in natural language, the AI creates the tool, provisions secure micro‑VMs, and enforces data‑owner approvals before any access. Pebble integrates with dozens of SaaS services (Slack, HubSpot, Stripe, etc.) and offers fine‑grained permission controls, audit logs, and secret‑less connections, aiming to replace ad‑hoc scripts and low‑code platforms for travel, e‑commerce, and software companies.
layout: provider
modified: '2026-11-24'
name: Pebble
nav: Providers
network: true
overview: 'Pebble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Internal Tools, No-Code, Automation, and Company.


  Pebble''s developer surface includes getting-started guide and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pebble Domain Security
  slug: shippebble-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: shippebble-com
tags:
- Artificial Intelligence
- Internal Tools
- No-Code
- Automation
- Company
website: https://shippebble.com/
---
