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
  title: ''
  type: Pricing
  url: https://www.ruka.ai/
- group: commercial
  href: https://artifacts.apis.io/rukaai/plans/rukaai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rukaai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/rukaai/security/rukaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rukaai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruka.ai
created: '2026-07-17'
description: Ruka.ai is a Spanish-language AI company, backed by 500 Global, that builds AI agents giving businesses control and visibility over their operating margin. Its agents automate operational processes, process invoices, detect cost-saving opportunities and anomalies, and alert teams to variations in real time so they can reduce operational costs and make better data-driven decisions. Ruka.ai is a SaaS product presented through a marketing website at ruka.ai; as of this enrichment pass it publishes no public developer API, OpenAPI specification, developer portal, or documentation surface.
image: https://ruka.ai/robotshero2.png
layout: provider
modified: '2026-07-21'
name: Ruka.ai
nav: Providers
network: true
overview: 'Ruka.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Cost Optimization.


  Ruka.ai''s developer surface includes pricing and 3 more developer resources.'
plans:
- name: Ruka.ai Plans Pricing
  plan_count: 4
  slug: rukaai-plans-pricing
random_paper: 37
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rukaai/rukaai-2026-09-02T154201.png
security:
- kind: domain-security
  name: Ruka.ai Domain Security
  slug: rukaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rukaai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Cost Optimization
- FinOps
- Operational Efficiency
- Invoice Processing
website: https://ruka.ai
---
