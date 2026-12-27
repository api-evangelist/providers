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
  href: https://artifacts.apis.io/tall-poppy/hosts/tall-poppy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tall-poppy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tall-poppy/security/tall-poppy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tall-poppy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallpoppy.com
coverage:
  checked: '2026-12-24'
  detail: Tall Poppy's own site (last readable 2025-12-08 via the Wayback Machine) sells an employee harassment-protection service with only an end-user app sign-in and no API, docs or SDK, and on 2026-12-24 both www.tallpoppy.com (Webflow, TLS alert internal error) and app.tallpoppy.com (Fastly "unknown domain") refused to serve.
  evidence:
  - status: TLS handshake failure (alert 80, no HTTP status)
    url: https://www.tallpoppy.com/
  - status: 301
    url: http://www.tallpoppy.com/
  - status: 500
    url: https://app.tallpoppy.com/
  - status: 200
    url: http://web.archive.org/web/20251208161459/https://www.tallpoppy.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Tall Poppy is an Ottawa-based company (Y Combinator Summer 2018, founded 2018) that protects employees against online harassment, sold to organizations as a digital-safety employee benefit: security awareness training, step-by-step safeguard setup, social listening and hate-site monitoring, risk assessment, and incident response and crisis support when staff are targeted. It ships an end-user web app and services, not a public developer API.'
layout: provider
modified: '2026-12-24'
name: Tall Poppy
nav: Providers
network: true
overview: Tall Poppy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Human Resources, Online Harassment, and Digital Safety.
random_paper: 2
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.8
      score: 1.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.85
  coverage:
    artifact_dirs: 5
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
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tall Poppy Domain Security
  slug: tall-poppy-domain-security
  summary_line: DMARC
slug: tall-poppy
tags:
- Company
- Security
- Human Resources
- Online Harassment
- Digital Safety
- Employee Benefits
website: https://tallpoppy.com
---
