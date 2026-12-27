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
- group: auth
  href: https://artifacts.apis.io/trace/security/trace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tracehq.com
- group: agent
  href: https://artifacts.apis.io/trace/llms/trace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trace-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paylocity.com/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paylocity.com/company/protecting-our-clients/privacy-center.html
created: '2026-07-17'
description: Trace (tracehq.com) is a workforce planning, headcount management, and procurement platform where companies plan and manage headcount as their most important investment, offering instant workforce analytics and headcount planning. Trace was backed by 500 Global and Uncork Capital, was acquired by Paylocity (now branded "TraceHQ, A Paylocity Company"), and the standalone Trace app is being sunset in early 2026 as the product folds into Paylocity for Finance headcount planning. Trace publishes no public developer portal, API documentation, or SDKs.
image: https://cdn.prod.website-files.com/5ef4b38e0873bc075da0a368/63c3a3bc9efaf3129d6806c2_Main%20Trace.png
layout: provider
modified: '2026-07-21'
name: Trace
nav: Providers
network: true
overview: Trace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Planning, Headcount Planning, Human Resources, and Finance.
random_paper: 7
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trace/trace-2026-09-02T164015.png
security:
- kind: domain-security
  name: Trace Domain Security
  slug: trace-domain-security
  summary_line: DMARC
slug: trace
tags:
- Company
- Workforce Planning
- Headcount Planning
- Human Resources
- Finance
- Analytics
- Procurement
website: https://tracehq.com
---
