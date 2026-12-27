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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/exceldashboard-ai/plans/exceldashboard-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exceldashboard-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/exceldashboard-ai/llms/exceldashboard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exceldashboard-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/exceldashboard-ai/well-known/exceldashboard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exceldashboard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/exceldashboard-ai/hosts/exceldashboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exceldashboard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/exceldashboard-ai/vendors/exceldashboard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exceldashboard-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exceldashboard.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exceldashboard.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.exceldashboard.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.exceldashboard.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.exceldashboard.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.exceldashboard.ai/mcp/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.exceldashboard.ai/mcp/guides
- group: auth
  href: https://artifacts.apis.io/exceldashboard-ai/security/exceldashboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exceldashboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exceldashboard.ai/
coverage:
  checked: '2026-11-07'
  detail: API reference page is HTML without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.exceldashboard.ai/mcp/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: ExcelDashboard AI provides an AI-powered reporting platform that transforms Excel or CSV data into professional business reports, interactive dashboards, and editable PowerPoint presentations. The service automates data analysis, generates executive summaries, charts, and KPI visualizations, and supports export to PowerPoint, Word, and Excel. It targets business analysts, marketing, finance, and operations teams seeking to streamline reporting workflows with AI assistance.
image: https://www.exceldashboard.ai/metaimg-reporting-v2.png
layout: provider
modified: '2026-11-07'
name: ExcelDashboard AI
nav: Providers
network: true
overview: 'ExcelDashboard AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Reporting, Excel, Dashboards, and Business.


  ExcelDashboard AI''s developer surface includes pricing, documentation, changelog, API reference, getting-started guide, and 9 more developer resources.'
plans:
- name: ExcelDashboard AI Plans Pricing
  plan_count: 2
  slug: exceldashboard-ai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ExcelDashboard AI Domain Security
  slug: exceldashboard-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exceldashboard-ai
tags:
- Artificial Intelligence
- Reporting
- Excel
- Dashboards
- Business
website: https://exceldashboard.ai/
---
