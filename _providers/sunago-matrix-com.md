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
api_count: 1
apis:
- description: Public API documentation pages for SUNAGO Matrix providing timesheet and project management features.
  name: SUNAGO Matrix API
  slug: sunago-matrix-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sunago-matrix-com/plans/sunago-matrix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunago-matrix-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sunago-matrix-com/llms/sunago-matrix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunago-matrix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sunago-matrix-com/well-known/sunago-matrix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunago-matrix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunago-matrix-com/hosts/sunago-matrix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sunago-matrix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunago-matrix-com/vendors/sunago-matrix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sunago-matrix-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://sunago-matrix.com/help-center
- group: start
  title: ''
  type: GettingStarted
  url: https://sunago-matrix.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://sunago-matrix.com/help-center/whats-new
- group: auth
  href: https://artifacts.apis.io/sunago-matrix-com/security/sunago-matrix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunago-matrix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunago-matrix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sunago-matrix.com/prices
- group: company
  title: ''
  type: Blog
  url: https://sunago-matrix.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunago-matrix.com/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunago-matrix.com/Privacy-Policy
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract was found despite probing common spec URLs on the API host.
  evidence:
  - status: 404
    url: https://api.sunago-matrix.com/openapi.json
  - status: 404
    url: https://api.sunago-matrix.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SUNAGO Matrix provides free timesheet and project management software tailored for consulting firms. It offers modules for timesheets, expenses, approvals, project management, CRM, HR, standard hours, cost tracking, resource allocation, and consultant CV building. The platform is cloud‑based, free for basic use, and charges per active user for premium modules. SUNAGO Matrix aims to streamline consulting operations, improve billing accuracy, and integrate with existing workflows.
image: https://sunago-matrix.com/og-default.png
layout: provider
modified: '2026-11-25'
name: SUNAGO Matrix
nav: Providers
network: true
overview: 'SUNAGO Matrix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Timesheets, Project Management, CRM, Human Resources, and Consulting.


  SUNAGO Matrix''s developer surface includes support, getting-started guide, changelog, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: SUNAGO Matrix Plans Pricing
  plan_count: 3
  slug: sunago-matrix-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 18.8
      score: 11.6
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SUNAGO Matrix Domain Security
  slug: sunago-matrix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sunago-matrix-com
tags:
- Timesheets
- Project Management
- CRM
- Human Resources
- Consulting
- Payroll
website: https://sunago-matrix.com/
---
