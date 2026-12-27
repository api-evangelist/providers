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
    agent_skills: documented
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
  score: 0.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/perscient/plans/perscient-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perscient-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/perscient/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/perscient/hosts/perscient-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perscient-hosts.yml
- group: other
  href: https://artifacts.apis.io/perscient/vendors/perscient-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perscient-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perscient.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.perscient.com/plans
- group: company
  title: ''
  type: Blog
  url: https://www.perscient.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.perscient.com/v1/docs
- group: auth
  href: https://artifacts.apis.io/perscient/security/perscient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perscient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perscient.com
coverage:
  checked: '2026-12-18'
  detail: No public developer program or API documentation discovered on the website.
  evidence:
  - status: 404
    url: https://www.perscient.com/openapi.json
  - status: 404
    url: https://www.perscient.com/openapi.yaml
  - status: 404
    url: https://www.perscient.com/swagger.json
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Perscient is a data analytics company that provides AI-driven insights for financial services. It offers a platform that aggregates market data, applies machine learning models, and delivers actionable intelligence to help investors make informed decisions. The company focuses on integrating alternative data sources, real-time analytics, and customizable dashboards for portfolio management and risk assessment. Perscient aims to enhance decision-making processes across the finance industry through advanced analytics and data science solutions.
image: https://cdn.prod.website-files.com/689cab1000ac9c2ff1894bbf/68cb3cda0f08eace0662b724_Perscient%20Logo%20SEO_onBlack.jpg
layout: provider
modified: '2026-12-18'
name: Perscient
nav: Providers
network: true
overview: 'Perscient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Narrative Intelligence, Market Intelligence, and Business Intelligence.


  Perscient''s developer surface includes pricing, engineering blog, API reference, and 7 more developer resources.'
plans:
- name: Perscient Plans Pricing
  plan_count: 7
  slug: perscient-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perscient Domain Security
  slug: perscient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: perscient-signature-card-catalog
  slug: perscient-signature-card-catalog
  url: https://artifacts.apis.io/perscient/skills/perscient-signature-card-catalog.md
slug: perscient
tags:
- Narrative Intelligence
- Market Intelligence
- Business Intelligence
website: https://www.perscient.com
---
