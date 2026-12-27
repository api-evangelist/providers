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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tryprism/security/tryprism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryprism-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tryprism/plans/tryprism-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryprism-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://tryprism.com
- group: commercial
  title: ''
  type: Pricing
  url: https://tryprism.com/pricing
created: '2026-07-17'
description: Prism (tryprism.com) is a San Francisco, Y Combinator-backed AI-powered recruiting agency that delivers qualified talent leads to hiring teams faster and more affordably than traditional recruiters. Clients describe the role they need to fill, Prism's AI handles sourcing, screening, and candidate outreach end-to-end, and clients interview only pre-screened candidates. Pricing is 15% of first-year salary per hire (versus the typical 20-30% agency fee) plus a retainer to initiate and prioritize the search, charged only when a hire is made. As of this profile Prism operates as a managed recruiting service and publishes no public developer API, SDK, documentation, or discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tryprism.png
layout: provider
mcp_servers:
- description: Remote MCP server at tryprism.com over HTTP.
  name: Tryprism MCP Server
  slug: tryprism
modified: '2026-07-21'
name: Tryprism
nav: Providers
network: true
overview: 'Tryprism is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent Acquisition, Hiring, and Artificial Intelligence.


  Tryprism''s developer surface includes pricing and 3 more developer resources.'
plans:
- name: Tryprism Plans Pricing
  plan_count: 2
  slug: tryprism-plans-pricing
random_paper: 26
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.21
      facet: regulatory
      mean: 18.8
      score: 4.1
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tryprism/tryprism-2026-09-02T164440.png
security:
- kind: domain-security
  name: Tryprism Domain Security
  slug: tryprism-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryprism
tags:
- Company
- Recruiting
- Talent Acquisition
- Hiring
- Artificial Intelligence
- Staffing
- Human Resources
- Recruiting Agency
- Y Combinator
website: https://tryprism.com
---
