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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.kornferry.com/insights
- group: auth
  href: https://artifacts.apis.io/korn-ferry/security/korn-ferry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/korn-ferry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/korn-ferry/security/korn-ferry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/korn-ferry-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kornferry
- group: company
  title: ''
  type: Website
  url: https://www.kornferry.com
created: '2026-05-04'
description: Korn Ferry is a global organizational consulting firm that helps companies design optimal organization structures, recruit and develop talent, and drive performance. The firm offers services across executive search, leadership development, organizational strategy, total rewards, and talent acquisition. Korn Ferry serves clients across industries with a combination of consulting, data, and digital products.
layout: provider
modified: '2026-10-06'
name: Korn Ferry
nav: Providers
network: true
overview: 'Korn Ferry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Talent Management, Executive Search, Human Resources, and Leadership Development.


  Korn Ferry''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 18.8
      score: 8.0
      weight: 0.15
    base: 6.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.76
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/korn-ferry/korn-ferry-2026-06-20T184140.png
security:
- kind: domain-security
  name: Korn Ferry Domain Security
  slug: korn-ferry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Korn Ferry Trust Center
  slug: korn-ferry-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, GDPR
slug: korn-ferry
tags:
- Consulting
- Talent Management
- Executive Search
- Human Resources
- Leadership Development
website: https://www.kornferry.com
---
