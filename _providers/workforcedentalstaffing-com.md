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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Workforce Dental Staffing (no public documentation found)
  name: Workforce Dental Staffing API
  slug: workforce-dental-staffing-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/workforcedentalstaffing-com/well-known/workforcedentalstaffing-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workforcedentalstaffing-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/workforcedentalstaffing-com/well-known/workforcedentalstaffing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workforcedentalstaffing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/workforcedentalstaffing-com/hosts/workforcedentalstaffing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workforcedentalstaffing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/workforcedentalstaffing-com/vendors/workforcedentalstaffing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workforcedentalstaffing-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/workforcedentalstaffing-com/security/workforcedentalstaffing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workforcedentalstaffing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workforcedentalstaffing.com/
- group: company
  title: ''
  type: Blog
  url: https://www.workforcedentalstaffing.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.workforcedentalstaffing.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.workforcedentalstaffing.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.workforcedentalstaffing.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workforcedentalstaffing.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workforcedentalstaffing.com/terms-and-conditions
coverage:
  checked: '2026-11-29'
  detail: No public API documentation or machine‑readable contract was found for Workforce Dental Staffing.
  evidence:
  - status: 200
    url: https://www.workforcedentalstaffing.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: WORKFORCE provides temporary and permanent staffing for dental offices, offering hygienists, assistants, and front‑desk personnel across the United States and Canada. It serves independent dental practices, dental service organizations (DSOs), and new offices, handling employer‑of‑record functions such as payroll, insurance, and licensing compliance. The platform matches vetted, license‑verified professionals to open shifts or full‑time roles based on location and specialty.
image: https://www.workforcedentalstaffing.com/brand/og-default.png
layout: provider
modified: '2026-11-28'
name: WORKFORCE
nav: Providers
network: true
overview: 'WORKFORCE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dental Staffing, Temp Staffing, Permanent Placement, and DSO Services.


  WORKFORCE''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 14.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WORKFORCE Domain Security
  slug: workforcedentalstaffing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workforcedentalstaffing-com
tags:
- Dental Staffing
- Temp Staffing
- Permanent Placement
- DSO Services
website: https://workforcedentalstaffing.com/
---
