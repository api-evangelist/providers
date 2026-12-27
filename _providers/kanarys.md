---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kanarysinc
coverage:
  checked: '2026-08-23'
  detail: Kanarys sold its IP and name to a chief-diversity-officer special-purpose vehicle in mid-2024 and its domain has since been abandoned — kanarys.com served the real site through 22 April 2026 and by 17 May 2026 became a GoDaddy parking lander that answers HTTP 200 with the same 114-byte redirect stub for every path, including a randomly generated control path, /openapi.json and /.well-known/agent-card.json.
  evidence:
  - status: 200
    url: https://kanarys.com/
  - status: 200
    url: https://kanarys.com/this-is-a-control-path-a7f3d9
  - status: 200
    url: https://kanarys.com/openapi.json
  - status: 200
    url: https://kanarys.com/.well-known/agent-card.json
  - status: 200
    url: https://kanarys.com/.well-known/security.txt
  - status: 200
    url: https://kanarys.com/sitemap.xml
  - status: 0
    url: https://api.kanarys.com/
  - status: 0
    url: https://docs.kanarys.com/
  - status: 0
    url: https://developer.kanarys.com/
  - status: 200
    url: https://api.github.com/orgs/Kanarysinc
  - status: 404
    url: https://pypi.org/pypi/kanarys/json
  - status: 404
    url: https://registry.npmjs.org/kanarys
  - status: 200
    url: https://www.linkedin.com/company/kanarysinc
  reason: defunct
  state: none
created: '2026-08-23'
description: 'Kanarys, Inc. was a Dallas, Texas workforce-analytics company founded in 2018 by Mandy Price, Star Carter and Bennie King. Its SaaS platform combined employee experience surveys, demographic and cultural data, anonymous employee reviews and peer benchmarking to give enterprise HR and diversity leaders analytics on workplace inclusion. Integration with customer HRIS, ATS and payroll systems was delivered as managed, per-customer connectors run by Kanarys staff rather than as a self-serve public API, and the company never published a developer portal, an OpenAPI or any other machine-readable contract. Kanarys raised a $5M Series A, counted 7-Eleven and Yum! Brands among its customers, and in mid-2024 sold its intellectual property and name to a special-purpose vehicle formed by a group of former chief diversity officers; co-founder Mandy Price left for the Draper Richards Kaplan Foundation in February 2025. The company now operates no public web surface: kanarys.com served the
  real site as recently as 22 April 2026 and is a GoDaddy parking lander as of 17 May 2026, and no successor domain resolves.'
layout: provider
modified: '2026-08-23'
name: Kanarys
nav: Providers
network: true
overview: Kanarys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, HR Technology, Workforce Analytics, and Employee Experience.
random_paper: 1
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.82
      facet: regulatory
      mean: 18.8
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 1
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 1.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: kanarys
tags:
- Company
- Human Resources
- HR Technology
- Workforce Analytics
- Employee Experience
- Diversity Equity and Inclusion
- Surveys
- Benchmarking
- Analytics
- Enterprise Software
---
