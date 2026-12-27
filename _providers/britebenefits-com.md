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
  href: https://artifacts.apis.io/britebenefits-com/hosts/britebenefits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/britebenefits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/britebenefits-com/vendors/britebenefits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/britebenefits-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.britebenefits.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.britebenefits.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.britebenefits.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.britebenefits.com/blog
- group: auth
  href: https://artifacts.apis.io/britebenefits-com/security/britebenefits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/britebenefits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://britebenefits.com/
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI or other machine‑readable contract was found at the API host (api.britebenefits.com) despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.britebenefits.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Brite Benefits provides a digital benefits communication platform that transforms traditional plan documents into mobile‑friendly benefit guides. The service includes built‑in decision support, multilingual translation, and engagement analytics, helping brokers and HR teams deliver clear, year‑round benefits information to employees. By centralizing benefit data and offering interactive tools, Brite aims to improve employee understanding and enrollment experiences across the United States.
layout: provider
modified: '2026-12-13'
name: Brite Benefits
nav: Providers
network: true
overview: 'Brite Benefits is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits, Human Resources, Software-as-a-Service, and Digital Communication.


  Brite Benefits'' developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.8
      score: 7.4
      weight: 0.15
    base: 9.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 14.3
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brite Benefits Domain Security
  slug: britebenefits-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: britebenefits-com
tags:
- Company
- Benefits
- Human Resources
- Software-as-a-Service
- Digital Communication
website: https://britebenefits.com/
---
