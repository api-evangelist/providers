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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/inclusively/llms/inclusively-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inclusively-llms.txt
- group: agent
  href: https://artifacts.apis.io/inclusively/well-known/inclusively-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inclusively-well-known.yml
- group: other
  href: https://artifacts.apis.io/inclusively/hosts/inclusively-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inclusively-hosts.yml
- group: other
  href: https://artifacts.apis.io/inclusively/vendors/inclusively-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inclusively-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://inclusively.com/press/
- group: start
  title: ''
  type: Login
  url: https://auth.inclusively.com/u/login/
- group: auth
  href: https://artifacts.apis.io/inclusively/security/inclusively-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inclusively-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inclusively.com/
coverage:
  checked: '2026-12-04'
  detail: The provider's website returns JavaScript‑rendered HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://inclusively.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Inclusively provides a workforce intelligence platform called Retain that helps employees discover and use workplace support resources, while giving benefits leaders real‑time visibility into utilization and needs. Founded as a hiring platform, it evolved into a broader solution offering Retain Advisor and Retain Navigator to improve employee access, reduce HR friction, and enable data‑backed investment decisions for employers.
image: https://inclusively.com/opengraph-image?a1670f50db8a6aa6
layout: provider
modified: '2026-12-04'
name: Inclusively
nav: Providers
network: true
overview: Inclusively is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce, Intelligence, Human Resources, and Benefits.
random_paper: 7
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    base: 7.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inclusively/inclusively-2026-12-08T220312.png
security:
- kind: domain-security
  name: Inclusively Domain Security
  slug: inclusively-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inclusively
tags:
- Company
- Workforce
- Intelligence
- Human Resources
- Benefits
website: https://inclusively.com/
---
