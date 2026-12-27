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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/clean/llms/clean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clean-llms.txt
- group: agent
  href: https://artifacts.apis.io/clean/well-known/clean-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clean-well-known.yml
- group: other
  href: https://artifacts.apis.io/clean/hosts/clean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clean-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryclean.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tryclean.ai/support
- group: auth
  title: ''
  type: Security
  url: https://www.tryclean.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryclean.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.tryclean.ai/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://www.tryclean.ai/team/pavan-kumar
- group: auth
  href: https://artifacts.apis.io/clean/security/clean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clean-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryclean.ai/
coverage:
  checked: '2026-12-14'
  detail: The provider’s documentation site is heavily JavaScript‑rendered, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.tryclean.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Clean provides revenue intelligence for sales agents and teams, using AI to predict which companies are likely to buy their products. It aggregates dated company records, buyer signals, and scoring models to help identify prospects, understand why they might buy now, and suggest outreach strategies. The platform aims to replace traditional prospecting tools with automated, data-driven insights for B2B sales.
image: https://www.tryclean.ai/og.jpg?v=7
layout: provider
modified: '2026-12-14'
name: Clean
nav: Providers
network: true
overview: 'Clean is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Revenue Intelligence, Artificial Intelligence, Sales Enablement, and B2B.


  Clean''s developer surface includes support and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 13.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clean Domain Security
  slug: clean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clean
tags:
- Company
- Revenue Intelligence
- Artificial Intelligence
- Sales Enablement
- B2B
website: https://www.tryclean.ai/
---
