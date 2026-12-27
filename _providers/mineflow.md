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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mineflow/plans/mineflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mineflow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mineflow/hosts/mineflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mineflow-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mineflow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mineflow.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mineflow.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mineflow.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mineflow.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/mineflow/security/mineflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mineflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://mineflow.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://mineflow.ai/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: 'Mineflow is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-21'
name: Mineflow
nav: Providers
network: true
overview: 'Mineflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mineral Exploration, Geology, Data Science, Research, and Database.


  Mineflow''s developer surface includes pricing, documentation, getting-started guide, and 6 more developer resources.'
plans:
- name: Mineflow Plans Pricing
  plan_count: 5
  slug: mineflow-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 35.7
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mineflow Domain Security
  slug: mineflow-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mineflow
tags:
- Mineral Exploration
- Geology
- Data Science
- Research
- Database
- Artificial Intelligence
website: http://mineflow.ai/
---
