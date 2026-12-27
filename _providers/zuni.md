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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/zuni/hosts/zuni-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zuni-hosts.yml
- group: other
  href: https://artifacts.apis.io/zuni/vendors/zuni-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zuni-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zuni/security/zuni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zuni.app
coverage:
  checked: '2026-12-24'
  detail: zuni.app is a one-page holding site ("AI agents for high-value professional work", Get in touch) that returns the same shell for every path, api.zuni.app and docs.zuni.app do not resolve, and Y Combinator lists the company as inactive.
  evidence:
  - status: 200
    url: https://zuni.app
  - status: 200
    url: https://zuni.app/privacy
  - status: 0
    url: https://api.zuni.app/
  - status: 0
    url: https://docs.zuni.app/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Zuni is a London-based Y Combinator (Summer 2024) startup building AI agents for high-value professional work: agents that take on the email, admin and internal tooling that eats a knowledge worker''s week, end to end. Its site, zuni.app, is a single holding page with a contact link, and the company publishes no public API, SDK, developer documentation or MCP server; Y Combinator''s directory lists the company as inactive.'
layout: provider
modified: '2026-12-24'
name: Zuni
nav: Providers
network: true
overview: Zuni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Productivity, and Generative AI.
plans:
- name: Zuni Plans Pricing
  plan_count: 0
  slug: zuni-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Zuni Rate Limits
  slug: zuni-rate-limits
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zuni Domain Security
  slug: zuni-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zuni
tags:
- Company
- Artificial Intelligence
- AI Agents
- Productivity
- Generative AI
- Y Combinator
website: https://zuni.app
---
