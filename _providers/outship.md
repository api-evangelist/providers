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
  href: https://artifacts.apis.io/outship/hosts/outship-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outship-hosts.yml
- group: build
  href: https://artifacts.apis.io/outship/integrations/outship-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/outship-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/outship/vendors/outship-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/outship-vendors.yml
- group: auth
  href: https://artifacts.apis.io/outship/security/outship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outship.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outship.ai/terms
- group: start
  title: ''
  type: Login
  url: https://app.outship.ai/login
- group: other
  title: ''
  type: X
  url: https://x.com/outshipai
coverage:
  checked: '2026-12-23'
  detail: Outship is a recruiting product whose site (outship.ai) offers only sign-in and a cal.com demo booking; no docs, API reference, llms.txt or contract exists on outship.ai, app.outship.ai or api.outship.ai (which does not resolve).
  evidence:
  - status: 200
    url: https://outship.ai
  - status: 404
    url: https://outship.ai/docs
  - status: 404
    url: https://outship.ai/llms.txt
  - status: 200
    url: https://app.outship.ai/login
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Outship (Outship AI) is a Y Combinator-backed recruiting platform that records and analyzes how engineering candidates use coding agents such as Claude Code and Codex. Employers import a task repo from GitHub and send candidates an invite link for a take-home or interview, and Outship spins up a cloud workspace for them to work in. Outship publishes no public API, developer documentation or machine-readable contract; its Terms of Service mention APIs only generically as part of its Services.
image: https://outship.ai/og.png
layout: provider
modified: '2026-12-23'
name: Outship
nav: Providers
network: true
overview: Outship is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Technical Interviews, and Developer Tools.
random_paper: 20
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Outship Domain Security
  slug: outship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outship
tags:
- Company
- Recruiting
- Hiring
- Technical Interviews
- Developer Tools
- Artificial Intelligence
- Coding Agents
website: https://outship.ai
---
